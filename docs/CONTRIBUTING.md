# Development
  ## Kanban Board  
    https://gitlab.pg.innopolis.university/addonmine/LISA/-/boards

    **Column Entry Criteria:**   
    - **To Do:** Issues with complete description, assigned labels, and owner  
    - **In Progress:** Branches created, linked to issues, active development  
    - **Review:** MR created, passing CI checks, minimum 1 approval required  
    - **Done:** MR merged, issue resolved, branch deleted  

  ## Git Workflow  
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

  ## Secrets Management  
    - Store in `.env` (development) and GitHub Secrets (production)  
    - Never commit secrets to repository  
    - Rotate keys quarterly  

---