# Specs

One file per feature, `docs/specs/<feature>.md`, saying what "done" means before any code is
written. The reviewer subagent checks changes against it.

Template:

```markdown
# Spec: <feature>
## Why
<Link to the goal in VISION.md this serves>
## Requirements
- <Behaviour, stated so it can be tested>
## Edge cases
- <Empty, error, limits, infeasible inputs>
## Acceptance criteria
- [ ] <Observable result>
## Out of scope
- <Explicitly not part of this feature>
```
