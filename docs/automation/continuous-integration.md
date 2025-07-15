# Continuous Integration for LISA

Our CI pipeline is configured using GitLab CI/CD with the following workflow files:

[`.gitlab-ci.yml`](/.gitlab-ci.yml) - Main CI/CD configuration file  

**Tools:**  
- `black`: Code formatting  
- `mypy`: Static typing  
- `pytest`: Test execution  
- `trivy`: Vulnerability scanning  

[View CI Runs](https://gitlab.pg.innopolis.university/addonmine/LISA/-/pipelines)  
