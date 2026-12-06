# DevPilot AI — Data Models

**Version:** 0.2 — Working Draft  
**Status:** Conceptual data model; subject to change after product discovery  
**Related documents:** [PRD](./PRD.md) · [Architecture](./ARCHITECTURE.md) · [Agent Workflow](../AGENT_WORKFLOW.md)

## 1. Purpose

This document defines the logical data models DevPilot AI may need to support its incident investigation workflow and preserve useful investigation knowledge.

The models cover:

- Users and the software projects they can access.
- Reported incidents and investigation activity.
- Technical evidence and probable root-cause findings.
- Proposed corrective actions, developer approvals and execution results.
- Verification outcomes and investigation reports.
- Retrieval of relevant historical incidents.

This is a **conceptual model**, not a final database schema. Field types, constraints, indexes, retention rules and storage technology must be finalized during detailed design.

## 2. Modeling Principles

1. **An incident is the central record.** Investigation data must be traceable to the incident that produced it.
2. **Evidence is separate from conclusions.** A log line or source-code reference is evidence; a probable root cause is an interpretation supported by evidence.
3. **Preserve investigation history.** Do not overwrite earlier findings or execution outcomes when an investigation continues.
4. **Approval is explicit.** A proposed action must not be treated as approved merely because it was generated or recommended.
5. **Execution is auditable.** Record who approved an action, what was attempted, and what happened.
6. **Historical incidents are references, not proof.** Similarity can guide an investigation but cannot establish the current incident's root cause.
7. **Keep V1 focused.** Model only the information needed for the incident investigation lifecycle; avoid introducing speculative infrastructure or billing models.

## 3. Core Data Models

### 3.1 User

Represents a person who accesses DevPilot AI.

| Field | Description |
|---|---|
| id | Unique user identifier |
| name | User's display name |
| email | User's email address; must be unique |
| created_at | Account creation timestamp |
| updated_at | Last update timestamp |

**Relationships**
- One user may own or be associated with multiple projects.
- A user may submit incidents, approve actions and perform manual searches.

> Authentication credentials, tokens and secrets must not be stored as plain text in this model. Their handling belongs in the security and authentication design.

### 3.2 Project

Represents a software project connected to DevPilot AI.

| Field | Description |
|---|---|
| id | Unique project identifier |
| name | Project name |
| repository_url | Repository location, when connected |
| owner_id | User who owns the project |
| created_at | Project creation timestamp |
| updated_at | Last update timestamp |

**Relationships**
- One user can own multiple projects.
- One project can have multiple incidents.

Project membership and role-based access may be added when team collaboration requirements are validated. The current model does not assume a finalized organization or team structure.

### 3.3 Incident

Represents a software problem submitted for investigation.

| Field | Description |
|---|---|
| id | Unique incident identifier |
| project_id | Project affected by the incident |
| reported_by | User who submitted the incident |
| title | Short incident title |
| description | Problem description supplied by the developer |
| affected_component | Endpoint, service or component, when known |
| error_message | Initial error message, when available |
| status | Current incident lifecycle status |
| created_at | Incident creation timestamp |
| updated_at | Last update timestamp |

**Suggested status values**

- `reported`
- `investigating`
- `awaiting_approval`
- `resolved`
- `unresolved`
- `closed`

These are proposed values. Exact transitions and whether additional states are needed must be defined with the workflow.

**Relationships**
- One project can have multiple incidents.
- One incident can have multiple investigation runs, evidence records, findings, actions and reports.

### 3.4 Investigation Run

Represents one attempt or session to investigate an incident.

This model separates the incident itself from the work performed to investigate it. An incident may need more than one investigation as new evidence becomes available.

| Field | Description |
|---|---|
| id | Unique investigation-run identifier |
| incident_id | Incident being investigated |
| initiated_by | User or system actor that initiated the run |
| status | Run status, such as running, completed or failed |
| started_at | Investigation start timestamp |
| completed_at | Investigation completion timestamp, when available |
| summary | Short summary of the investigation run |

**Relationships**
- One incident can have multiple investigation runs.
- One investigation run can collect multiple evidence records and produce multiple findings.
- Findings and reports should retain their investigation-run reference where applicable.

### 3.5 Evidence

Stores technical information collected during an investigation.

Evidence must preserve its origin so a developer can inspect and assess the basis for a finding.

| Field | Description |
|---|---|
| id | Unique evidence identifier |
| incident_id | Related incident |
| investigation_run_id | Investigation run that collected it |
| evidence_type | Log, source code, database, configuration, infrastructure or other supported type |
| content | Relevant evidence content or a concise extracted excerpt |
| source_reference | File path, log reference, query reference or other source locator |
| collected_at | Time the evidence was collected |
| metadata | Optional structured context, such as line number or timestamp |

**Important considerations**
- Keep source references wherever possible so evidence can be revisited.
- Avoid copying secrets, credentials or unnecessary personal data into evidence content.
- Large logs or files may eventually need external or object storage; this is not a storage decision made by this document.
- Evidence should not be silently rewritten when later investigation produces a different interpretation.

### 3.6 Finding / Root-Cause Hypothesis

Represents an observation or possible explanation produced during an investigation.

A finding is separate from evidence because an interpretation may change as more evidence is collected.

| Field | Description |
|---|---|
| id | Unique finding identifier |
| incident_id | Related incident |
| investigation_run_id | Investigation run that produced the finding |
| title | Short finding title |
| description | Explanation of the observation or hypothesis |
| finding_type | Observation, possible cause or root-cause conclusion |
| confidence | Optional confidence assessment |
| status | Proposed, supported, rejected or unconfirmed |
| created_at | Finding creation timestamp |

**Relationships**
- One incident can have multiple findings.
- A finding can be supported by multiple evidence records.
- Evidence may support or contradict a finding; it must not be assumed to prove it automatically.

Confidence values and evidence-linking details require further design. A numerical confidence score must not be presented as certainty.

### 3.7 Action

Stores a proposed corrective action and its lifecycle.

| Field | Description |
|---|---|
| id | Unique action identifier |
| incident_id | Related incident |
| investigation_run_id | Investigation run that proposed the action |
| description | Proposed change or operation |
| rationale | Why the action is recommended |
| risk_level | Assessed risk, when available |
| status | Proposed, approved, rejected, executing, executed or failed |
| created_at | Action proposal timestamp |
| updated_at | Last status update timestamp |

**Relationships**
- One incident can have multiple proposed actions.
- An action may have an approval record and one or more execution attempts.

An action being proposed does not authorize execution. The system must also check the actor's permissions and applicable safeguards.

### 3.8 Action Approval

Records a developer's explicit decision about a proposed action.

| Field | Description |
|---|---|
| id | Unique approval-record identifier |
| action_id | Action being reviewed |
| reviewed_by | User who made the decision |
| decision | Approved or rejected |
| comment | Optional reviewer comment |
| decided_at | Decision timestamp |

**Rules**
- Approval must be associated with a specific action.
- Rejection must prevent that action from executing.
- Changes to an approved action should require a new review rather than reusing the earlier approval.
- Approval does not bypass authorization checks or safety restrictions.

### 3.9 Action Execution

Records an attempt to carry out an approved action.

| Field | Description |
|---|---|
| id | Unique execution identifier |
| action_id | Action being executed |
| approval_id | Approval authorizing this execution |
| executed_by | User or authorized system actor |
| status | Started, succeeded or failed |
| execution_result | Summary of the result |
| started_at | Execution start timestamp |
| completed_at | Execution completion timestamp, when available |

**Rules**
- Execution must reference a valid approval.
- Failed attempts must remain recorded.
- An execution record is not proof that the incident was resolved; verification is a separate step.

### 3.10 Verification

Stores the outcome of checks performed after an action or investigation.

| Field | Description |
|---|---|
| id | Unique verification identifier |
| incident_id | Related incident |
| action_execution_id | Execution being verified, when applicable |
| verified_by | User or system actor that performed verification |
| verification_method | Test, health check, manual check or other method |
| result | Passed, failed or inconclusive |
| details | Verification output or explanation |
| verified_at | Verification timestamp |

**Relationships**
- One incident can have multiple verification records.
- A verification may refer to an action execution.
- A passed verification should be based on recorded checks, not merely on successful execution.

### 3.11 Investigation Report

Stores a readable summary of an investigation.

| Field | Description |
|---|---|
| id | Unique report identifier |
| incident_id | Related incident |
| investigation_run_id | Investigation run summarized |
| summary | Incident and investigation summary |
| root_cause_summary | Confirmed or probable root cause; clearly identify uncertainty |
| recommendations | Recommended corrective actions |
| verification_summary | Verification outcome |
| remaining_issues | Known unresolved questions or limitations |
| created_at | Report creation timestamp |

A report should summarize and reference the relevant findings, evidence, actions and verification records. It should not replace those underlying records.

## 4. Model Relationships

The following diagram shows the proposed logical relationships.

```mermaid
erDiagram
    USER ||--o{ PROJECT : owns
    USER ||--o{ INCIDENT : reports
    PROJECT ||--o{ INCIDENT : contains
    INCIDENT ||--o{ INVESTIGATION_RUN : has
    INCIDENT ||--o{ EVIDENCE : collects
    INVESTIGATION_RUN ||--o{ EVIDENCE : produces
    INCIDENT ||--o{ FINDING : has
    INVESTIGATION_RUN ||--o{ FINDING : produces
    EVIDENCE }o--o{ FINDING : supports_or_contradicts
    INCIDENT ||--o{ ACTION : proposes
    INVESTIGATION_RUN ||--o{ ACTION : proposes
    ACTION ||--o{ ACTION_APPROVAL : receives
    USER ||--o{ ACTION_APPROVAL : reviews
    ACTION ||--o{ ACTION_EXECUTION : has
    ACTION_APPROVAL ||--o{ ACTION_EXECUTION : authorizes
    INCIDENT ||--o{ VERIFICATION : has
    ACTION_EXECUTION o|--o{ VERIFICATION : is_verified_by
    INCIDENT ||--o{ INVESTIGATION_REPORT : produces
    INVESTIGATION_RUN ||--o{ INVESTIGATION_REPORT : summarizes
```

The diagram is conceptual. Exact cardinalities, optional relationships and deletion behavior must be confirmed during schema design.

## 5. Historical Incident Knowledge

Completed investigation records can become references for future investigations.

For V1, historical knowledge can be derived from existing incident, evidence, finding, action, verification and report records rather than introducing a separate knowledge entity immediately.

A future retrieval process may use information such as:

- Incident title and description.
- Error messages and relevant technical context.
- Findings and their supporting evidence.
- Corrective actions and their outcomes.
- Verification results.

**Retrieval rules**
1. Search for potentially similar historical incidents when a new investigation begins.
2. Allow developers to search previous incidents manually.
3. Present retrieved incidents as references with their investigation outcomes.
4. Investigate the current incident independently.
5. Never assume that similar symptoms imply an identical root cause.

The retrieval index, embeddings, vector database and storage strategy are intentionally not finalized here.

## 6. Data Integrity and Audit Considerations

The detailed schema should enforce the following principles:

- Every incident belongs to a valid project.
- Investigation records remain associated with their incident.
- Evidence retains its source and collection context where available.
- Findings can be traced to supporting or contradicting evidence.
- Every action decision records who made it and when.
- Executions reference the approval that authorized them.
- Verification results remain separate from execution results.
- Reports can be traced to the investigation run they summarize.
- Timestamps use a consistent timezone strategy, preferably UTC.
- Sensitive data is protected through access controls, encryption and appropriate retention policies.

Deletion, archival, audit retention and tenant-isolation policies remain open design decisions.

## 7. Database Considerations

**Proposed primary database: PostgreSQL.**

The current architecture identifies a database/data layer, and the earlier conceptual model proposed PostgreSQL for structured application and investigation data. PostgreSQL is therefore a proposal, not an irreversible technology decision.

The final database design should be based on:
- Validated product requirements.
- Expected query and retrieval patterns.
- Data volume and retention requirements.
- Access-control and isolation requirements.
- Whether evidence content requires separate file or object storage.

No vector database or specific embedding technology is selected by this document.

## 8. Decisions and Open Questions

### Current proposals

- Incident is the central business record.
- Investigation runs preserve separate investigation attempts.
- Evidence and findings are separate concepts.
- Actions, approvals, executions and verification are separate records.
- Investigation reports summarize, rather than replace, detailed records.
- Historical incidents are reusable references, not guaranteed solutions.
- PostgreSQL is the proposed primary database.

### Open questions

- What project access and team roles are required for the first release?
- Which incident and investigation statuses are necessary?
- How much raw log or source-code content should be retained?
- What is the retention and deletion policy for incident data?
- Should evidence files be stored in the database or external storage?
- What search strategy is sufficient for V1, and when is semantic retrieval justified?
- What audit details are required for approvals and executions?

These questions should be resolved using product discovery, security requirements and implementation constraints before finalizing the physical schema.

## 9. Document Status

**Version:** 0.2 — Working Draft  
**Status:** Conceptual model for review  
**Database schema:** Not implemented  
**Storage technology:** Not finalized  
**Next step:** Review this model against the PRD, architecture and security requirements before creating database tables or ORM models.
