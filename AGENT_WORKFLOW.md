# DevPilot AI — Agent Workflow

## *1*. Purpose

Define how DevPilot investigates software incidents, identifies possible root causes, recommends fixes, and verifies results.

## 2. Agent Lifecycle

1. **Understand** – Collect the incident description and available details.
2. **Inspect** – Identify the project, relevant endpoint, and related files.
3. **Investigate** – Analyze logs, trace functions, and collect technical evidence using tools.
4. **Diagnose** – Identify possible root causes and support them with evidence.
5. **Plan** – Prepare recommended solutions.
6. **Approve** – Ask the developer for permission before making changes.
7. **Execute** – Perform approved actions using authorized tools.
8. **Verify** – Run tests or checks to confirm the result.
9. **Report** – Present findings, changes, and verification results.

## *3*. Agent Decision Rules

- If information is missing, ask the developer or inspect other available sources.
- If evidence is insufficient, continue investigating instead of guessing.
- If a tool fails, handle the error and retry when appropriate.
- If the cause is unclear, present multiple possible causes with their supporting evidence.
- Never execute changes without the required approval.

## 4. Failure Handling

| Situation            | Agent behavior                         |
| -------------------- | -------------------------------------- |
| Missing information  | Ask or collect more evidence           |
| Tool execution fails | Retry or report the error              |
| Root cause unclear   | Continue investigation                 |
| No solution found    | Explain findings and limitations       |
| Tests fail           | Report failure and investigate further |
| Approval rejected    | Stop the proposed change               |

## 5. Human Approval

Developer approval is required before executing actions that modify code, data, or external systems.

## 6. Final Output

Every completed investigation should provide:

- Incident summary
- Identified root cause or possible causes
- Supporting evidence
- Recommended solution
- Actions performed
- Test and verification results
- Remaining issues

## 7. Example

**Problem:** FastAPI `GET /orders` returns HTTP 500.

**Workflow:** Understand incident → Inspect endpoint → Investigate logs and functions → Diagnose cause → Recommend fix → Get approval → Execute → Verify → Report.

---

**Document status:** V1
