# DevPilot AI — Architecture

## 1. Overview

DevPilot AI is an AI-powered Incident Investigation Assistant.

## 2. Architecture Approach

Feature-based Modular Monolith.

## 3. High-Level Architecture

See the high-level architecture diagram.

## 4. System Components

- Frontend
- Backend API
- AI Orchestrator
- Investigation Engine
- Tool System
- Knowledge System
- Database

## 5. Architecture Principles

- Modular design
- Clear responsibilities
- Human approval
- Security
- Maintainability






## 5. Module Responsibilities

| Module | Responsibility |
|---|---|
| Frontend | Developer interface |
| Backend API | Request handling and authentication |
| AI Orchestrator | Controls investigation workflow |
| Investigation Engine | Incident analysis and evidence correlation |
| Tool System | Accesses code, logs and databases |
| Knowledge System | Stores and retrieves historical incidents |
| Data Layer | Stores application data |




## 6. Communication & Data Flow

### 6.1 Communication Flow

1. Frontend sends incident details to Backend API.
2. Backend API validates the request.
3. Backend API sends the incident to AI Orchestrator.
4. AI Orchestrator requests historical incidents from Knowledge System.
5. Investigation Engine analyzes the incident.
6. Investigation Engine requests evidence through Tool System.
7. Tool System collects information from source code, logs, databases and configuration.
8. Investigation Engine returns findings to AI Orchestrator.
9. AI Orchestrator prepares the investigation result.
10. Backend API returns the result to Frontend.

### 6.2 Data Flow

- Incident details flow from Frontend to Backend API.
- Investigation requests flow to AI Orchestrator.
- Historical information flows between Knowledge System and Database.
- Technical evidence flows from external systems through Tool System.
- Investigation findings flow back to AI Orchestrator.
- Investigation reports and records are stored in Database.

### 6.3 Approval Flow

1. DevPilot recommends a corrective action.
2. Developer reviews the recommendation.
3. Developer approves or rejects the action.
4. Only approved and permitted actions can execute.
5. DevPilot verifies the result.
6. Execution details are saved in the investigation report.
