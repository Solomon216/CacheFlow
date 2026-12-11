## Description

Briefly describe the changes in this PR.

## Related Issue

Fixes #(issue number) / Relates to #(issue number)

## Type of Change

- [ ] Bug fix (non-breaking change fixing an issue)
- [ ] New feature (non-breaking change adding functionality)
- [ ] Breaking change (fix or feature causing existing functionality to change)
- [ ] Documentation update
- [ ] Refactoring / Code quality
- [ ] Performance improvement
- [ ] Test coverage increase
- [ ] Dependency update

## Changes Made

- 
- 
- 

## Testing

Describe how you tested these changes:

- [ ] All existing tests pass (`pytest tests/ -v`)
- [ ] New unit tests added for new functionality
- [ ] Integration tests pass (CLI commands work end-to-end)
- [ ] Manual testing performed (describe):
- [ ] Benchmark regression tested (if applicable)

## Code Quality

- [ ] Ruff lint passes (`ruff check cacheflow/ tests/`)
- [ ] Ruff format passes (`ruff format cacheflow/ tests/ --check`)
- [ ] MyPy type check passes (`mypy cacheflow/`)
- [ ] No new warnings introduced

## Documentation

- [ ] README.md updated (if user-facing change)
- [ ] docs/ updated (if applicable)
- [ ] Docstrings added/updated for public APIs
- [ ] CLI help text updated (if new flags/commands)
- [ ] CHANGELOG.md entry added (for notable changes)

## Checklist

- [ ] My code follows the project's style guidelines
- [ ] I have performed a self-review of my code
- [ ] I have commented complex logic where necessary
- [ ] My changes generate no new warnings/errors
- [ ] Any dependent changes have been merged and published

## Screenshots / Demo (if applicable)

Add screenshots, asciicast, or demo output showing the feature working.

---

**Reviewer Notes**: Please verify the design principles are maintained (deterministic scheduling, append-only history, protected messages, durable checkpoints, reproducibility).