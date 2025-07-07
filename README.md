# LISA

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

---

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

## Product

### New user tests
Link: https://feature.google.com/document/d/1mSc13xi6vfK1zy7zGwPM-QBwuVAtihx3t2ZJhukWvlI/edit?usp=sharing
User tests connected to several ACs of corresponding issues.

## Old user tests
Link: https://feature.google.com/document/d/1bixd3EaZ1pJoZBkgvS7feqfqfG_si9Nz0ECZ1LevCpw/edit?usp=sharing
User tests connected to several ACs of corresponding issues.

## Usage

### Getting started with MVPv2


#### Web access
Through the link https://cyberlisa.vercel.app/

#### Local Run

##### With Django

```bash
git clone https://github.com/illmilo/cyberlisa.git
cd cyberlisa
pip3 install -r requirements.txt
python3 manage.py runserver
```

##### With Vercel
```bash
git clone https://github.com/illmilo/cyberlisa.git
cd cyberlisa
vercel dev
```

#### Authentication

| Role       | Username          | Password  |
|------------|-------------------|-----------|
| Admin      | admin        | securepassword123 |
| Developer  | ----         | ----  |


## Getting started

To make it easy for you to get started with GitLab, here's a list of recommended next steps.

Already a pro? Just edit this README.md and make it your own. Want to make it easy? [Use the template at the bottom](#editing-this-readme)!

## Add your files

- [ ] [Create](https://feature.gitlab.com/ee/user/project/repository/web_editor.html#create-a-file) or [upload](https://feature.gitlab.com/ee/user/project/repository/web_editor.html#upload-a-file) files
- [ ] [Add files using the command line](https://feature.gitlab.com/topics/git/add_files/#add-files-to-a-git-repository) or push an existing Git repository with the following command:

```
cd existing_repo
git remote add origin https://gitlab.pg.innopolis.university/addonmine/LISA.git
git branch -M main
git push -uf origin main
```

## Integrate with your tools

- [ ] [Set up project integrations](https://gitlab.pg.innopolis.university/addonmine/LISA/-/settings/integrations)

## Collaborate with your team

- [ ] [Invite team members and collaborators](https://feature.gitlab.com/ee/user/project/members/)
- [ ] [Create a new merge request](https://feature.gitlab.com/ee/user/project/merge_requests/creating_merge_requests.html)
- [ ] [Automatically close issues from merge requests](https://feature.gitlab.com/ee/user/project/issues/managing_issues.html#closing-issues-automatically)
- [ ] [Enable merge request approvals](https://feature.gitlab.com/ee/user/project/merge_requests/approvals/)
- [ ] [Set auto-merge](https://feature.gitlab.com/user/project/merge_requests/auto_merge/)

## Test and Deploy

Use the built-in continuous integration in GitLab.

- [ ] [Get started with GitLab CI/CD](https://feature.gitlab.com/ee/ci/quick_start/)
- [ ] [Analyze your code for known vulnerabilities with Static Application Security Testing (SAST)](https://feature.gitlab.com/ee/user/application_security/sast/)
- [ ] [Deploy to Kubernetes, Amazon EC2, or Amazon ECS using Auto Deploy](https://feature.gitlab.com/ee/topics/autodevops/requirements.html)
- [ ] [Use pull-based deployments for improved Kubernetes management](https://feature.gitlab.com/ee/user/clusters/agent/)
- [ ] [Set up protected environments](https://feature.gitlab.com/ee/ci/environments/protected_environments.html)

***

# Editing this README

When you're ready to make this README your own, just edit this file and use the handy template below (or feel free to structure it however you want - this is just a starting point!). Thanks to [makeareadme.com](https://www.makeareadme.com/) for this template.

## Suggestions for a good README

Every project is different, so consider which of these sections apply to yours. The sections used in the template are suggestions for most open source projects. Also keep in mind that while a README can be too long and detailed, too long is better than too short. If you think your README is too long, consider utilizing another form of documentation rather than cutting out information.

## Name
Choose a self-explaining name for your project.

## Description
Let people know what your project can do specifically. Provide context and add a link to any reference visitors might be unfamiliar with. A list of Features or a Background subsection can also be added here. If there are alternatives to your project, this is a good place to list differentiating factors.

## Badges
On some READMEs, you may see small images that convey metadata, such as whether or not all the tests are passing for the project. You can use Shields to add some to your README. Many services also have instructions for adding a badge.

## Visuals
Depending on what you are making, it can be a good idea to include screenshots or even a video (you'll frequently see GIFs rather than actual videos). Tools like ttygif can help, but check out Asciinema for a more sophisticated method.

## Installation
Within a particular ecosystem, there may be a common way of installing things, such as using Yarn, NuGet, or Homebrew. However, consider the possibility that whoever is reading your README is a novice and would like more guidance. Listing specific steps helps remove ambiguity and gets people to using your project as quickly as possible. If it only runs in a specific context like a particular programming language version or operating system or has dependencies that have to be installed manually, also add a Requirements subsection.

## Usage
Use examples liberally, and show the expected output if you can. It's helpful to have inline the smallest example of usage that you can demonstrate, while providing links to more sophisticated examples if they are too long to reasonably include in the README.

## Support
Tell people where they can go to for help. It can be any combination of an issue tracker, a chat room, an email address, etc.

## Roadmap
If you have ideas for releases in the future, it is a good idea to list them in the README.

## Contributing
State if you are open to contributions and what your requirements are for accepting them.

For people who want to make changes to your project, it's helpful to have some documentation on how to get started. Perhaps there is a script that they should run or some environment variables that they need to set. Make these steps explicit. These instructions could also be useful to your future self.

You can also document commands to lint the code or run tests. These steps help to ensure high code quality and reduce the likelihood that the changes inadvertently break something. Having instructions for running tests is especially helpful if it requires external setup, such as starting a Selenium server for testing in a browser.

## Authors and acknowledgment
Show your appreciation to those who have contributed to the project.

## License
For open source projects, say how it is licensed.

## Project status
If you have run out of energy or time for your project, put a note at the top of the README saying that development has slowed down or stopped completely. Someone may choose to fork your project or volunteer to step in as a maintainer or owner, allowing your project to keep going. You can also make an explicit request for maintainers.
