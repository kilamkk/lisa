```mermaid
graph TB
  subgraph External_Users
    RedTeam[Red Team / Attackers]
    BlueTeam[Blue Team / Defenders]
    Trainers[Training Supervisors]
  end

  subgraph LISA_System
    WebUI[Web Interface (Django)]
    MCP[LLM-based MCP Module]
    AgentManager[Agent Manager]
    CI[CI/CD (GitLab/Jenkins)]
    Agents[Simulated Agents]
    Templates[Activity Templates (YAML/JSON)]
  end

  subgraph Infrastructure
    AD[Active Directory / LDAP]
    SIEM[Monitoring Systems (SIEM/EDR/NTA)]
    InternalApps[Internal Apps (Mail, Git, Web)]
  end

  RedTeam --> WebUI
  BlueTeam --> WebUI
  Trainers --> WebUI

  WebUI --> AgentManager
  WebUI --> CI
  WebUI --> Templates
  WebUI --> MCP

  MCP --> Templates

  AgentManager --> Agents
  Agents --> InternalApps
  Agents --> AD
  Agents --> SIEM
```
