```mermaid
flowchart TD
    %% Stakeholders
    RedTeam["Red Team / Attackers"]
    BlueTeam["Blue Team / Defenders"]
    Trainers["Training Supervisors"]

    %% LISA Core Components
    WebUI["Web Interface (Django)"]
    MCP["MCP Module"]
    AgentManager["Agent Manager"]
    CI["CI/CD Tools"]
    Templates["Behavior Templates"]
    Agents["Simulated User Agents"]

    %% External Infrastructure
    AD["Active Directory / LDAP"]
    SIEM["Monitoring Tools"]
    InternalApps["Internal Apps"]

    %% Flows: Stakeholders → Web UI
    RedTeam --> WebUI
    BlueTeam --> WebUI
    Trainers --> WebUI

    %% Web UI → Internal Components
    WebUI --> AgentManager
    WebUI --> CI
    WebUI --> Templates
    WebUI --> MCP

    %% MCP uses templates
    MCP --> Templates

    %% Agent lifecycle
    AgentManager --> Agents

    %% Agents interact with infra
    Agents --> AD
    Agents --> InternalApps
    Agents --> SIEM
```
