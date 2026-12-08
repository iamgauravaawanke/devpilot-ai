# DevPilot AI — Implementation Plan

## 1. Purpose

This document defines the implementation roadmap for DevPilot AI V1.

The goal is to build an AI-powered incident investigation assistant that helps developers investigate software issues, identify probable root causes using evidence, recommend fixes, and verify approved changes.

**V1 objective:** Build a working end-to-end incident investigation workflow before adding advanced AI capabilities.

## 2. V1 Implementation Workflow

The system will follow this workflow:

1. Developer submits an incident.
2. DevPilot understands the problem.
3. DevPilot inspects the connected project.
4. It searches relevant code and collects evidence.
5. It investigates the possible cause.
6. It generates a diagnosis and recommends a solution.
7. Developer reviews and approves the proposed action.
8. DevPilot executes approved actions.
9. It runs tests and verifies the result.
10. It generates an investigation report.

## 3. Implementation Phases

### Phase 1 — Project Foundation

**Goal:** Prepare the backend development environment.

Tasks:
- Review the existing repository.
- Finalize the backend folder structure.
- Configure Python and Poetry.
- Set up FastAPI.
- Configure environment variables.
- Add basic logging and error handling.
- Configure `.gitignore`.
- Create a health-check endpoint.

**Expected result:** A running FastAPI backend with a working health endpoint.

### Phase 2 — Database

**Goal:** Establish the database foundation.

Tasks:
- Configure PostgreSQL connection.
- Set up SQLAlchemy.
- Create database models.
- Implement database session management.
- Add initial migrations.
- Test database operations.

Initial entities:
- User
- Project
- Incident
- Evidence
- Action
- Investigation Report

**Expected result:** Backend can connect to PostgreSQL and perform basic database operations.

### Phase 3 — Project Inspection

**Goal:** Allow DevPilot to understand a developer's codebase.

Tasks:
- Validate project paths.
- List project files and directories.
- Read source files.
- Search code by keyword or identifier.
- Find function definitions.
- Extract function calls.
- Trace relevant code relationships.
- Exclude unnecessary directories such as `.git` and `.venv`.

**Expected result:** DevPilot can inspect a project and identify code relevant to an incident.

### Phase 4 — Incident Management

**Goal:** Allow developers to submit and manage incidents.

Tasks:
- Create incident API.
- Store incident details.
- Retrieve incident information.
- Track incident status.
- Associate incidents with projects.

**Expected result:** Developers can submit incidents and retrieve their details.

### Phase 5 — Agent Orchestrator

**Goal:** Build the central agent execution system.

Tasks:
- Implement the agent loop.
- Manage investigation state.
- Select appropriate tools.
- Execute tool calls.
- Handle tool failures.
- Control investigation steps.
- Prevent uncontrolled execution.

**Expected result:** The orchestrator can manage an investigation by selecting and executing tools in the correct sequence.

### Phase 6 — Investigation Engine

**Goal:** Collect and organize technical evidence.

Tasks:
- Read application logs.
- Investigate relevant source code.
- Inspect available database information.
- Connect related evidence.
- Generate root-cause hypotheses.
- Track supporting evidence and confidence.
- Identify missing information.

**Expected result:** DevPilot can investigate an incident and produce evidence-backed findings.

### Phase 7 — LLM Diagnosis

**Goal:** Use an LLM to analyze collected evidence.

Tasks:
- Integrate an LLM.
- Prepare investigation context.
- Analyze collected evidence.
- Generate probable root causes.
- Explain the reasoning.
- Recommend possible fixes.
- Clearly distinguish facts from assumptions.

**Expected result:** DevPilot generates a structured diagnosis and recommended solution based on investigation evidence.

### Phase 8 — Approval, Verification and Reporting

**Goal:** Safely execute approved solutions and verify outcomes.

Tasks:
- Generate proposed actions.
- Request developer approval.
- Execute approved actions only.
- Record action results.
- Run relevant tests.
- Verify whether the issue is resolved.
- Generate an investigation report.

**Expected result:** Developers can review proposed fixes, approve actions, and receive verification results.

### Phase 9 — Minimal Frontend

**Goal:** Provide a simple interface for using DevPilot.

Tasks:
- Set up React frontend.
- Create incident submission page.
- Display investigation status.
- Display findings and evidence.
- Show recommended solutions.
- Provide approval controls.
- Display the final report.

**Expected result:** Developers can use DevPilot through a basic web interface.

### Phase 10 — V1 Release

**Goal:** Prepare the application for real-world testing.

Tasks:
- Perform end-to-end testing.
- Test failure scenarios.
- Evaluate diagnosis quality.
- Verify approval and permission controls.
- Fix critical issues.
- Configure deployment.
- Prepare README and setup documentation.

**Expected result:** A deployable V1 ready for controlled testing with real software incidents.

## 4. Development Principles

Follow these principles throughout implementation:

1. **80/20 principle:** Build essential features first.
2. **Modular monolith:** Keep the architecture simple and modular.
3. **Single orchestrator:** Use one central orchestrator for V1.
4. **Evidence first:** Do not generate root-cause conclusions without supporting evidence.
5. **Human approval:** Require approval before actions that modify code, data, or external systems.
6. **Security first:** Apply permissions and safe execution controls from the beginning.
7. **Continuous testing:** Test each feature as it is implemented.
8. **Incremental development:** Complete and verify one phase before moving to the next one.

## 5. V1 Scope

### Included in V1

- Project inspection
- Code search and function tracing
- Incident management
- Agent orchestration
- Log and database investigation
- Evidence collection
- LLM-based diagnosis
- Recommended fixes
- Human approval
- Controlled action execution
- Test execution and verification
- Investigation reports
- Minimal web interface

### Postponed Beyond V1

- Multi-agent architecture
- Advanced RAG and knowledge retrieval
- Complex autonomous code modifications
- Advanced dashboards and analytics
- Large-scale enterprise integrations
- Advanced MCP integrations

These features can be considered after the core V1 workflow is working.

## 6. Definition of V1 Completion

V1 will be considered complete when a developer can:

1. Connect or select a software project.
2. Submit a software incident.
3. Allow DevPilot to inspect relevant project files.
4. Receive an investigation supported by technical evidence.
5. Understand the probable root cause.
6. Review a recommended solution.
7. Approve or reject the proposed action.
8. Execute an approved action.
9. Verify the outcome through tests.
10. Receive a final investigation report.

## 7. Current Progress

| Phase | Description | Status |
|---|---|---|
| 1 | Project Foundation | In Progress |
| 2 | Database | Not Started |
| 3 | Project Inspection | Not Started |
| 4 | Incident Management | Not Started |
| 5 | Agent Orchestrator | Not Started |
| 6 | Investigation Engine | Not Started |
| 7 | LLM Diagnosis | Not Started |
| 8 | Approval, Verification and Reporting | Not Started |
| 9 | Minimal Frontend | Not Started |
| 10 | V1 Release | Not Started |

## 8. Immediate Next Step

Complete **Phase 1 — Project Foundation**:

- Validate `pyproject.toml`.
- Install FastAPI and Uvicorn using Poetry.
- Create the initial backend application.
- Implement the health-check endpoint.
- Run the backend locally.

The implementation will proceed phase by phase, with each phase tested before moving to the next one.
