# Plans

One file per feature, `docs/plans/<feature>.md`: the steps to implement a spec, saved from plan
mode. When the work is done, move the plan to `docs/plans/archive/`.

Template:

```markdown
# Plan: <feature>
Spec: docs/specs/<feature>.md · Status: in progress
## Approach
<2–5 sentences: key decisions and why>
## Phases
- [ ] 1. <step> — files: … — check: <test/command>
- [ ] 2. <step> — files: … — check: …
## Risks / open questions
- …
## Done when
- All acceptance criteria in the spec have passing tests; `pytest` and `ruff check .` are clean
```
