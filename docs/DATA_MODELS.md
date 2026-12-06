# DevPilot AI — Data Models

## 1. Purpose

Define the main data models required to store users, projects, incidents, investigation evidence, actions, and reports.

## 2. Data Models

### 1. User

Stores information about users who access DevPilot.

| Field      | Purpose               |
| ---------- | --------------------- |
| id         | Unique user ID        |
| name       | User name             |
| email      | User email            |
| created_at | Account creation date |

### 2. Project

Stores the software projects connected to DevPilot.

| Field          | Purpose                   |
| -------------- | ------------------------- |
| id             | Unique project ID         |
| name           | Project name              |
| repository_url | Repository location       |
| owner_id       | User who owns the project |
| created_at     | Project creation date     |

### 3. Incident

Stores reported software problems.

| Field       | Purpose                      |
| ----------- | ---------------------------- |
| id          | Unique incident ID           |
| project_id  | Related project              |
| title       | Incident title               |
| description | Problem description          |
| status      | Current investigation status |
| created_at  | Incident creation date       |

### 4. Evidence

Stores technical information collected during an investigation.

| Field            | Purpose                                      |
| ---------------- | -------------------------------------------- |
| id               | Unique evidence ID                           |
| incident_id      | Related incident                             |
| evidence_type    | Log, source code, database, or configuration |
| content          | Collected evidence or finding                |
| source_reference | File path, log reference, or other source    |
| created_at       | Evidence collection date                     |

### 5. Action

Stores proposed and executed corrective actions.

| Field            | Purpose                                   |
| ---------------- | ----------------------------------------- |
| id               | Unique action ID                          |
| incident_id      | Related incident                          |
| description      | Proposed change or action                 |
| status           | Proposed, approved, rejected, or executed |
| approved_by      | User who approved the action              |
| execution_result | Result of execution                       |
| created_at       | Action creation date                      |

### 6. Investigation Report

Stores the final investigation results.

| Field               | Purpose                           |
| ------------------- | --------------------------------- |
| id                  | Unique report ID                  |
| incident_id         | Related incident                  |
| root_cause          | Identified or probable root cause |
| recommendations     | Suggested solutions               |
| verification_result | Test or verification outcome      |
| summary             | Final investigation summary       |
| created_at          | Report creation date              |

## 3. Model Relationships

- One User can own multiple Projects.
- One Project can have multiple Incidents.
- One Incident can have multiple Evidence records.
- One Incident can have multiple Actions.
- One Incident can have multiple Investigation Reports.

## 4. Primary Database

**Proposed:** PostgreSQL



It will store the structured application and investigation data.

## 5. Document Status

Version: V1\
Status: Initial conceptual data model
