name: User Story
description: Template for feature requests and user stories
title: "User Story: [Brief description]"
labels: ["user story"]
body:
  - type: markdown
    attributes:
      value: |
        ## User Story Description
  - type: textarea
    attributes:
      label: "As a [role], I want [feature] so that [benefit]"
      description: Complete this standard user story format
      placeholder: "As a developer, I want code formatting so that my code follows style guidelines"
    validations:
      required: true
  - type: textarea
    attributes:
      label: "Acceptance Criteria (GIVEN/WHEN/THEN)"
      description: Minimum 3 criteria required
      placeholder: |
        GIVEN a Python file
        WHEN the formatter runs
        THEN it outputs PEP8 compliant code
    validations:
      required: true
  - type: dropdown
    attributes:
      label: Priority
      options:
        - "P0 (Critical)"
        - "P1 (High)"
        - "P2 (Medium)"
        - "P3 (Low)"
    validations:
      required: true