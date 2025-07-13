<img src="logo.png" width="35px" align="right">

# LISA

## Usage
<<<<<<< HEAD
To run database: 
=======

### Getting started with MVPv2

The MVPv2 web product remains unchanged from MVPv1. Some completed work exists but it is not yet integrated.
A Windows implementation was demonstrated by a team member in the demo video, but it is not yet part of the main site.

#### Web access
Through the link https://cyberlisa.vercel.app/

#### Local Run

##### With Django

```bash
git clone https://github.com/illmilo/cyberlisa.git
cd cyberlisa
pip3 install -r requirements.txt
python3 manage.py runserver
>>>>>>> 204557a93253c8336900ce727441b3388a32109d
```

##### With Vercel
```bash
git clone https://github.com/illmilo/cyberlisa.git
cd cyberlisa
vercel dev
```

<<<<<<< HEAD
## Account Details
POSTGRES_USER: lisoon
=======
#### Authentication
>>>>>>> 204557a93253c8336900ce727441b3388a32109d

| Role       | Username          | Password  |
|------------|-------------------|-----------|
| Admin      | admin        | securepassword123 |
| Developer  | ----         | ----  |

## Architecture  

### Static View  
[Components Diagram](https://gitlab.pg.innopolis.university/addonmine/LISA/-/blob/2e070fab6740471ad1b6b5d9d068aff35839d7d6/docs/architecture/static-view/ComponentDiagram.png)  
- High cohesion: Modules handle single responsibilities  
- Loose coupling: Message-based inter-component communication  

### Dynamic View  
[Sequence Diagram](https://gitlab.pg.innopolis.university/addonmine/LISA/-/blob/2e070fab6740471ad1b6b5d9d068aff35839d7d6/docs/architecture/dynamic-view/SequenceDiagram.png)  
**Auth Flow Performance:** 320ms ±25ms in production  

### Deployment View  
[Deployment Diagram](https://gitlab.pg.innopolis.university/addonmine/LISA/-/blob/b9def859b2e8df7b38bd7eb5a81f41b3c4b33ee6/docs/architecture/deployment-view/deployment-diagram.png)  
 **Key deployment characteristics represented:**  

- Clear separation between:  
  - User-facing components  
  - Business logic  
  - Infrastructure components  
- Multiple agent nodes showing **horizontal scalability**  
- Communication protocols:  
  - HTTPS  
  - REST API  
  - JDBC  
  - gRPC  
  - SSH  

 **Monitoring coverage** across all critical components  

## Development

### Kanban Board  
  https://gitlab.pg.innopolis.university/addonmine/LISA/-/boards

**Column Entry Criteria:**   
- **To Do:** Issues with complete description, assigned labels, and owner  
- **In Progress:** Branches created, linked to issues, active development  
- **Review:** MR created, passing CI checks, minimum 1 approval required  
- **Done:** MR merged, issue resolved, branch deleted  

### Git Workflow  
We follow **GitHub Flow** adapted with these rules:  

**Issues:**  
- Created from [issue templates](.github/issue_templates/)  
- Labeled with `type` (bug/feature/feature), `priority`, and `component`  
- Assigned during sprint planning  

**Branches:**  
- Naming: `{type}/{issue#}-short-desc` (e.g., `feature/42-auth-system`)  
- Created from latest `main` branch  

**Commits:**  
- Format: `{type}: {message} (fixes #{issue})`  
- Types: `feat`, `fix`, `feature`, `refactor`, `test`  

**Merge Requests:**  
- Use [MR template](.github/merge_request_template.md)  
- Require:  
  - Passing CI checks  
  - 1+ approvals  
  - Linked issue  

**Merging:**  
- Squash merge for feature branches  
- Delete branches post-merge  

**Gitgraph:**  
```mermaid
gitGraph
   commit id: "Initial"
   branch feature/1-create-pseudo-users
   checkout feature/1-create-pseudo-users
   commit id: "feat: Add agents for pseudo users (fixes #1)"
   commit id: "test: Auth unit tests"
   branch feature/23-create-role-action-mappings
   commit id: "fix: role action mappings timeout"
   checkout main
   merge feature/23-create-role-action-mappings tag: "v1.0.1"
   checkout feature/1-create-pseudo-users
   merge main
   commit id: "chore: Resolve conflicts"
   checkout main
   merge feature/1-create-pseudo-users type: REVERSE tag: "v1.1.0"
   branch feature/19-windows-implementation
   commit id: "feature: Update windows agents"
   checkout main
   merge feature/19-windows-implementation
```

### Secrets Management  
- Store in `.env` (development) and GitHub Secrets (production)  
- Never commit secrets to repository  
- Rotate keys quarterly  

---

## Quality Assurance  

### Quality Attribute Scenarios  
We have documented our quality attribute scenarios based on ISO 25010 standard. 
See [Quality Attribute Scenarios](docs/quality-assurance/quality-attribute-scenarios.md) for details.

### Automated Tests  
**Tools:**  
- `pytest`: Main test runner with fixture support
- `unittest`: Built-in Python test framework
- `coverage.py`: Code coverage measurement
- `parameterized`: Data-driven test cases 

**Test Locations:**  
- [Unit tests](https://gitlab.pg.innopolis.university/addonmine/LISA/-/tree/84345c28d3048a64553665cd5b6d7293d19d8038/tests/unit) 
- [Integration tests](https://gitlab.pg.innopolis.university/addonmine/LISA/-/tree/84345c28d3048a64553665cd5b6d7293d19d8038/tests/integration)

### User acceptance tests

[User acceptance tests](https://gitlab.pg.innopolis.university/addonmine/LISA/-/blob/d04c527ab7d56f9fb91e8545e19f4d04ad77ba85/docs/quality-assurance/user-acceptance-tests.md)

---

## Build and Deployment  

### Continuous Integration  
Our CI pipeline is configured using GitLab CI/CD with the following workflow files:

[`.gitlab-ci.yml`](/.gitlab-ci.yml) - Main CI/CD configuration file  

**Tools:**  
- `black`: Code formatting  
- `mypy`: Static typing  
- `pytest`: Test execution  
- `trivy`: Vulnerability scanning  

[View CI Runs](https://gitlab.pg.innopolis.university/addonmine/LISA/-/pipelines)  

<<<<<<< HEAD
ports: "5433:5432"

## Demo

[cyberlisa.vercel.app](https://cyberlisa.vercel.app)

## Description

**Cyber Living Infrastructure Simulation Agent** (**CYBERLISA**) is a system that simulates realistic user behavior within an isolated training infrastructure of a cyber range.

## Local Run

### With Django

```bash
git clone https://github.com/illmilo/cyberlisa.git
cd cyberlisa
pip3 install -r requirements.txt
python3 manage.py runserver
```

### With Vercel
```bash
git clone https://github.com/illmilo/cyberlisa.git
cd cyberlisa
vercel dev
```

## License
This project is licensed under MIT License. View [LICENSE](LICENSE) to learn more.
=======
>>>>>>> 204557a93253c8336900ce727441b3388a32109d
