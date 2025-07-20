# LISA: Living Infrastructure Simulator Agent

<img src="logo.png" width="100px" align="left">

LISA - realistic user behavior simulator.  
🔗 Live Version: https://cyberlisa.vercel.app  
📺 Demo Video: https://drive.google.com/file/d/1_zqzv-FIxyTi2Ioalx1Tp621jkOGtqR6/view?usp=sharing  
📦 Changelog: [CHANGELOG.md](CHANGELOG.md)  
📄 License: [LICENSE](LICENSE)

---

## 📌 Project Goals & Description

**LISA (Living Infrastructure Simulation Agent)** simulates realistic, role-based user behavior inside an isolated cyber range to support security training and detection validation.

LISA consists of:  
- A web interface to manage agents and define behaviors  
- Cross-platform agents emulating user activity (Windows/Linux)  
- CI/CD-based deployment and monitoring integrations  

This enables SIEM, NTA, and EDR tools to detect activity patterns in a controlled but lifelike environment.

---

## Team members

Understanding who contributed to the project and in what way is important for transparency, recognition, and future collaboration. This section helps others (and your future selves) know who to contact about different parts of the system and gives credit to each team member's work.

| Name                        | Role              |
|-----------------------------|-------------------|
| Artemii Mashanov           | Backend/Cybersec  |
| Roman Voronin              | Backend           |
| Maximilian Mifsud Bonici   | Backend           |
| Milena Kuznetsova          | Frontend          |
| Malik Nurullin             | Frontend          |



---

## 🖼️ Project Context Diagram

This diagram outlines the high-level interactions between key stakeholders, the LISA system, and external infrastructure.

  ### Stakeholders
  - **Red Team**: Simulates attacks, benefits from realistic user activity
  - **Blue Team**: Detects and responds to anomalies in the cyber range
  - **Training Supervisors**: Configure agents, monitor student progress

  ### System Components
  - **Web Interface**: Admin UI for managing users, roles, and activity pools
  - **Agent Manager**: Handles generation, status tracking, and deployment of agents
  - **MCP Module**: AI assistant for suggesting realistic behaviors and debugging agents
  - **CI/CD Tools**: Automate deployment and update of agents across hosts
  - **Behavior Templates**: Stored YAML/JSON defining actions for each user role
  - **Simulated Agents**: Emulate realistic role-based activity on endpoints

  ### External Systems
  - **Active Directory / LDAP**: For authentication, network lookups
  - **SIEM, EDR, NTA**: Capture and analyze generated activity
  - **Internal Apps**: Git servers, email, browsers, and office tools used by agents

  ### Communication Flows
  - Agents communicate with real infrastructure to simulate normal activity
  - Monitoring systems receive logs and alerts based on those actions
  - The UI configures and updates agents, and triggers behavior templates


  🖼️ View diagram: [docs/architecture/static-view/context-diagram.md](docs/architecture/static-view/context-diagram.md)

---

## 🚧 Feature Roadmap

- [x] Web interface with role and agent management  
- [x] Cross-platform activity simulation  
- [x] CI/CD pipeline (GitLab + Vercel)  
- [x] YAML/JSON behavior configuration  
- [x] Static/Dynamic/Deployment architecture views  
- [ ] Agent behavior debugger and log analyzer  
- [ ] Central agent dashboard

---

## 🚀 Usage Instructions

  ### Web Access

  Go to: https://cyberlisa.vercel.app

  ### Local Setup (Django)

  ```bash
  git clone https://github.com/illmilo/cyberlisa.git  
  cd cyberlisa  
  pip install -r requirements.txt  
  python manage.py runserver
  ```
  ### Local Setup (Vercel)

  ```bash
  git clone https://github.com/illmilo/cyberlisa.git  
  cd cyberlisa  
  vercel dev
  ```

---

## Technological stack

This section gives a quick overview of the key technologies used across the project. It helps future developers understand the tech stack and where each tool or language was applied.

| Component       | Technologies / Tools Used                                              |
|----------------|------------------------------------------------------------------------|
| **Backend**     | Python (FastAPI / Flask), CI/CD with GitLab                           |
| **Frontend**    | Django, deployed via Vercel                                            |
| **Agents**      | Python + C++/C# (Windows), Python + Bash (Linux), packaged as .exe/.elf |
| **Automation Libraries** | PyAutoGUI, pywinauto (Windows); Xlib, xdotool, wmctrl (Linux)     |
| **Infrastructure** | Docker, PostgreSQL (for storing configurations and agent state)       |

---

## 🛠️ Installation / Deployment

Setup instructions, configs, and Docker info:  
[docs/deployment.md](docs/deployment.md)

---

## 🔗 Documentation Index

- Development Guide: [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md)
- Quality Attributes: [docs/quality-attributes/quality-attribute-scenarios.md](docs/quality-attributes/quality-attribute-scenarios.md)  
- Automated Tests: [docs/quality-assurance/automated-tests.md](docs/quality-assurance/automated-tests.md)  
- User Acceptance Tests: [docs/quality-assurance/user-acceptance-tests.md](docs/quality-assurance/user-acceptance-tests.md)  
- CI/CD Pipeline:  
  - CI: [docs/automation/continuous-integration.md](docs/automation/continuous-integration.md) 
- Architecture Overview: [docs/architecture/architecture.md](docs/architecture/architecture.md)  
  - Static View: [docs/architecture/static-view](docs/architecture/static-view)  
  - Dynamic View: [docs/architecture/dynamic-view](docs/architecture/dynamic-view)  
  - Deployment View: [docs/architecture/deployment-view](docs/architecture/deployment-view)

---

## 📄 License

MIT License. See [LICENSE](LICENSE)
