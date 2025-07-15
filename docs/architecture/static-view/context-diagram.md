```mermaid
graph TB

%% Stakeholders
RedTeam[Red Team / Attackers]
BlueTeam[Blue Team / Defenders]
Trainers[Training Supervisors]

%% System Core
WebUI[Web Interface (Django)]
MCP[MCP Module (LLM Assistant)]
AgentManager[Agent Manager]
CI[CI/CD Tools]
Templates[Behavior Templates (YAML/JSON)]
Agents[Simulated User Agents]

%% External Infrastructure
AD[Active Directory / LDAP]
SIEM[Monitoring Tools (SIEM / EDR / NTA)]
InternalApps[Internal Apps (Mail, Git, Web)]

%% Relationships
RedTeam --> WebUI
BlueTeam --> WebUI
Trainers --> WebUI

WebUI --> AgentManager
WebUI --> CI
WebUI --> Templates
WebUI --> MCP

MCP --> Templates

AgentManager --> Agents

Agents --> AD
Agents --> InternalApps
Agents --> SIEM
```
