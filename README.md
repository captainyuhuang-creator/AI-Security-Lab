# GenAI & Agentic Security Guardrails Lab

A practical Python security lab demonstrating common vulnerabilities and defense-in-depth mitigations for Large Language Model (LLM) and Agentic AI applications.

## Standards & Frameworks Referenced
* **OWASP Top 10 for LLM Applications (2025):** Mitigations for *LLM01 (Prompt Injection)*, *LLM02 (Sensitive Information Disclosure)*, and *LLM05 (Improper Output Handling)*.
* **OWASP Securing Agentic Applications Guide (v1.0):** Implementation of *Least Privilege Tool Access*, *Excessive Agency Prevention*, and *Human-in-the-Loop (HITL)* gates.
* **NIST AI Risk Management Framework (AI RMF 1.0):** Alignment with the **MAP** (identifying adversarial input/output risks) and **MANAGE** (runtime guardrails and audit logging) functions.

## Project Structure
* `demo_injection.py`: Contrasts an unhardened RAG assistant against a guarded assistant using input regex guardrails, context privilege separation, and output credential sanitization.
* `demo_agent_guardrails.py`: Demonstrates SQL injection prevention on LLM-generated database queries (using output validation + parameterized queries) and Role-Based Access Control (RBAC) for AI agent tool execution.

## Quick Start
    git clone https://github.com
    cd AI-Security-Lab
    python3 demo_injection.py
    python3 demo_agent_guardrails.py
