---
name: Technical Task
description: Technical implementation work
title: 'Tech: <title>'
labels: 'technical'
---

## Goal
[What needs to be achieved technically]

## Implementation Plan
1. [First step]
2. [Second step]
3. [Third step]

## Subtasks
<!-- Begin checklist (minimum 3 required) -->
- [ ] Make Windows implementation 
- [ ] Make Linux implementation
- [ ] Role-specific activities
<!-- End checklist -->

### Example
- [ ] Create the POST /api/v1/video/{id}/like route and its controller function.
- [ ] Implement the LikeService logic to handle successful like/unlike operations, 404 (video not found), and 409 (already liked) responses.
- [ ] Apply JWT authentication middleware to the new like route to ensure it's protected.
- [ ] Write unit tests for LikeService covering all scenarios.
- [ ] Document the new endpoint in the OpenAPI/Swagger spec.

## Dependencies
- Requires: #<issue_number>
- Related: #<issue_number>