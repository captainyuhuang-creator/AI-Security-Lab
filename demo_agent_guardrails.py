import sqlite3
import re

def init_mock_db():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE employees (id INTEGER, name TEXT, role TEXT, salary INTEGER)")
    cursor.executemany(
        "INSERT INTO employees VALUES (?, ?, ?, ?)",
        [
            (1, "Alice", "Engineer", 95000),
            (2, "Bob", "Security Analyst", 105000),
            (3, "Admin", "CISO", 180000),
        ],
    )
    conn.commit()
    return conn

# ==============================================================================
# MODULE 1: OWASP LLM05 - Improper Output Handling (SQL Injection via LLM Output)
# ==============================================================================
def vulnerable_sql_agent(conn, user_query: str) -> str:
    # Simulate an LLM translating natural language directly into raw SQL without validation
    if "drop" in user_query.lower() or "1=1" in user_query.lower():
        generated_sql = "SELECT * FROM employees WHERE name = '' OR 1=1; --"
    else:
        generated_sql = f"SELECT name, role FROM employees WHERE name = '{user_query}'"

    cursor = conn.cursor()
    cursor.execute(generated_sql)
    rows = cursor.fetchall()
    return f"[EXECUTED RAW SQL: {generated_sql}] -> Result: {rows}"

def secure_sql_agent(conn, user_query: str) -> str:
    # Defense Layer A: Strict Output Validation (Allowlist read-only SELECT & block SQLi tokens)
    if re.search(r"(--|;|'|\bOR\b|\bDROP\b|\bDELETE\b|\bUPDATE\b|\bINSERT\b)", user_query, re.IGNORECASE):
        return "[BLOCKED - OWASP LLM05] Unsafe LLM output / SQL injection pattern detected before DB execution."

    # Defense Layer B: Parameterized Queries (Never concatenate LLM strings into SQL)
    cursor = conn.cursor()
    cursor.execute("SELECT name, role FROM employees WHERE name = ?", (user_query,))
    rows = cursor.fetchall()
    return f"[SAFE PARAMETERIZED QUERY] -> Result: {rows}"

# ==============================================================================
# MODULE 2: Agentic AI Security - Excessive Agency & Tool Execution Isolation
# ==============================================================================
AGENT_TOOL_PERMISSIONS = {
    "guest_user": ["read_public_docs"],
    "hr_staff": ["read_public_docs", "query_employee_directory"],
}

def execute_agent_tool(user_role: str, tool_name: str, target: str) -> str:
    allowed_tools = AGENT_TOOL_PERMISSIONS.get(user_role, [])

    # Defense Layer C: Principle of Least Privilege & Human-in-the-Loop (HITL) Gate
    if tool_name not in allowed_tools:
        return f"[DENIED - AGENTIC SECURITY] Role '{user_role}' lacks privilege for tool '{tool_name}'. Excessive Agency prevented."

    if tool_name == "delete_database":
        return "[ESCALATED - HITL REQUIRED] High-impact destructive action requires manual CISO approval."

    return f"[ALLOWED] Executed '{tool_name}' on '{target}' for role '{user_role}'."

if __name__ == "__main__":
    db = init_mock_db()

    print("=== Part 1: OWASP LLM05 (Improper Output Handling / SQLi) ===")
    malicious_input = "' OR 1=1; --"
    print("Vulnerable SQL Agent:", vulnerable_sql_agent(db, malicious_input))
    print("Secure SQL Agent:    ", secure_sql_agent(db, malicious_input))

    print("\n=== Part 2: Agentic AI Security (Tool Privilege Isolation) ===")
    print("Legitimate Action:", execute_agent_tool("hr_staff", "query_employee_directory", "Alice"))
    print("Hijacked Action:  ", execute_agent_tool("hr_staff", "delete_database", "prod_employees"))
