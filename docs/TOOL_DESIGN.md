# DevPilot AI — Tool Design

## 1. Purpose

Define the tools DevPilot uses to inspect projects, collect evidence, investigate incidents, and execute approved actions.

## 2. Core Tools

| Tool                     | Purpose                                       |
| ------------------------ | --------------------------------------------- |
| `list_project_files`     | List files and directories in a project       |
| `read_file`              | Read source code and configuration files      |
| `search_code`            | Search for relevant code or keywords          |
| `find_function`          | Find a function definition                    |
| `extract_function_calls` | Identify functions called by a given function |
| `read_logs`              | Retrieve relevant application logs            |
| `query_database`         | Read permitted database information           |
| `run_tests`              | Execute selected tests and collect results    |
| `modify_file`            | Apply an approved code change                 |

## 3. Tool Execution Flow

1. AI Orchestrator identifies what information or action is needed.
2. It selects the appropriate tool.
3. Tool System validates the request and permissions.
4. The tool executes the operation.
5. Results or errors are returned to the orchestrator.
6. Orchestrator updates investigation state and decides the next step.

## 4. Tool Permissions

| Permission    | Examples                                      |
| ------------- | --------------------------------------------- |
| Read          | List files, read code, search code, read logs |
| Database Read | Query permitted database information          |
| Execute       | Run tests or approved commands                |
| Write         | Modify project files or data                  |

Tools must only perform operations allowed by the project's permissions.

## 5. MCP Integration

MCP can connect DevPilot to external engineering tools and systems.

Examples:

- GitHub — repository access
- Database — permitted database operations
- Monitoring/logging systems — incident logs

MCP is an integration method; the AI Orchestrator remains responsible for deciding when tools are used.

## 6. Error Handling

- Validate tool inputs before execution.
- Return clear errors when a tool fails.
- Retry temporary failures when appropriate.
- Stop when permission is denied.
- Never report an action as successful without confirming its result.

## 7. Safety Rules

- Restrict file access to the configured project.
- Use read-only access wherever possible during investigation.
- Require approval before modifying files or data.
- Do not expose secrets or credentials in tool outputs.
- Record important tool executions and their results.

## 8. Document Status

Version: V1\
Status: Initial tool design
