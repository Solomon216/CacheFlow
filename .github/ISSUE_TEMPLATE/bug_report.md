---
name: Bug report
about: Report a reproducible issue in CacheFlow
title: "[Bug]: "
labels: bug
assignees: ""
---

## Summary

Describe the bug briefly (1-2 sentences).

## Reproduction Steps

Provide the exact command or minimal workflow that triggers the issue.

```bash
# Exact command that fails
cacheflow ...
```

If applicable, include a minimal fixture/repository that reproduces the issue.

## Expected Behavior

What should have happened?

## Actual Behavior

What happened instead? Include error messages, stack traces, or incorrect output.

## Environment

| Property | Value |
|----------|-------|
| OS | (e.g., Ubuntu 22.04, macOS 14, Windows 11) |
| Python Version | (e.g., 3.12.3) |
| CacheFlow Version | (run `cacheflow --version`) |
| Installed Extras | (e.g., `pip list \| grep cacheflow`, or `[dev]`, `[bench]`, `[gpu]`) |
| AKV/SGLang Server | (version if applicable, or "offline mode") |

## Additional Context

- Logs (attach `trace.jsonl` if relevant)
- Screenshots
- Related issues or PRs
- Any workaround you've found

## Checklist

- [ ] I have searched existing issues for duplicates
- [ ] I have tested with the latest `main` branch
- [ ] I have provided a minimal reproduction case
