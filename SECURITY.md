# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in CacheFlow, please report it **privately** via:

- **GitHub Security Advisories**: [Report a vulnerability](https://github.com/Solomon216/CacheFlow/security/advisories/new) (preferred)
- **Email**: security@cacheflow.dev (replace with actual project email)

**Do not** post security issues publicly until they have been addressed.

### What to Include

Please provide:
- Description of the vulnerability
- Steps to reproduce (minimal example)
- Potential impact assessment
- Any suggested fixes

### Response Timeline

| Severity | Acknowledgment | Fix Target |
|----------|----------------|------------|
| Critical | 24 hours | 7 days |
| High | 48 hours | 14 days |
| Medium | 72 hours | 30 days |
| Low | 1 week | Next release |

## Supported Versions

| Version | Supported |
|---------|-----------|
| 0.1.x | ✅ Yes |
| < 0.1.0 | ❌ No |

## Security Architecture

### Read-Only Repository Processing

CacheFlow's repository analysis tools are **read-only by design**:
- Never writes to user repositories
- Never executes arbitrary shell commands from LLM output
- File tools restricted to configured repository root
- Path traversal attempts are rejected at the tool level

### Sandboxed Execution

- Deterministic file tools (`grep`, `read_file`, `list_dir`, `symbol_map`) produce byte-stable output
- No dynamic code execution or `eval()`
- Tool calls are canonicalized and deduplicated via checkpoint ledger

### Data Handling

| Artifact | Contains | Retention |
|----------|----------|-----------|
| `trace.jsonl` | Full execution history, tool inputs/outputs | User-controlled |
| `latest.json` | Checkpoint state (messages, cache ops, ledger) | User-controlled |
| `report.md/.json` | Analysis results, verdicts | User-controlled |
| `metrics.json` | Benchmark metrics (no repo data) | User-controlled |

**No telemetry, no external calls** unless explicitly configured (AKV endpoint).

### AKV Server Communication

If using live AKV/SGLang:
- Only communicates with explicitly configured endpoint (`CACHEFLOW_AKV_ENDPOINT`)
- Sends structured requests with explicit `drop_message`/`reposition` fields
- No credentials sent in request payloads (auth via headers if configured)

## Known Considerations

### Artifacts May Contain Sensitive Data

Traces and checkpoints capture:
- Repository file contents (from tools)
- LLM prompts and responses
- Tool execution results

**Recommendations:**
- Review artifacts before sharing
- Use `--out` to control output location
- Delete artifacts after analysis: `rm -rf artifacts/run-XXX`
- Consider encrypting artifact directories at rest

### Path Traversal Protection

All file tools validate paths against the configured `--repo` root:
```python
# Internal validation (simplified)
def validate_path(root: Path, target: Path) -> Path:
    resolved = target.resolve()
    if not resolved.is_relative_to(root.resolve()):
        raise SecurityError(f"Path traversal attempt: {target}")
    return resolved
```

### Dependency Security

- Dependencies pinned in `pyproject.toml`
- Dependabot monitors for vulnerabilities weekly
- CI runs security checks on every PR

## Disclosure Process

1. **Private report** received via Security Advisory or email
2. **Acknowledgment** within SLA (see table above)
3. **Investigation** and fix development (private fork if needed)
4. **Coordinated disclosure** with reporter
5. **Release** patched version with security note in CHANGELOG
6. **Public advisory** published on GitHub

## Security Hall of Fame

We recognize responsible disclosure:

| Researcher | Vulnerability | Date | Status |
|------------|---------------|------|--------|
| — | — | — | — |

*Be the first! Report a vulnerability responsibly.*

## Contact

For security questions (not vulnerability reports):
- Open a [GitHub Discussion](https://github.com/Solomon216/CacheFlow/discussions/categories/q-a)
- Tag `@Solomon216` in an issue with `security` label
