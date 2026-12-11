# CacheFlow

**Deterministic AI workflow runtime with AKV KV-cache management, checkpointing, replay, and benchmarking.**

---

## What is CacheFlow?

CacheFlow is a Python runtime for **deterministic, auditable execution of long-running AI workflows**. It combines:

- **Deterministic DAG orchestration** — Execution order fixed by validated code, not LLM decisions
- **AKV-aware KV-cache management** — Explicit `drop_message`/`reposition` with protected evidence retention
- **Checkpoint & replay** — Atomic checkpoints at every boundary; resume from any point
- **Reproducible benchmarking** — Built-in framework with synthetic & real workloads

## Why CacheFlow?

Traditional agent frameworks suffer from:

| Problem | CacheFlow Solution |
|---------|-------------------|
| 🔄 Non-deterministic execution | Enforced DAG scheduling |
| 💾 KV-cache bloat & cost | AKV cache policies with protected messages |
| 🔁 No resume capability | Durable checkpoints + duplicate prevention |
| 📊 No reproducible benchmarks | Built-in benchmark framework |
| 🔍 Lost audit trail | Append-only trace.jsonl |

## Quick Start

```bash
# Install
pip install -e .

# Validate workflow
cacheflow validate --workflow vulntriage

# Run demo
cacheflow run \
  --workflow vulntriage \
  --repo ./fixtures/demo_repo \
  --commit HEAD \
  --advisories ./fixtures/advisories.json \
  --out ./artifacts/run-001

# Inspect results
cacheflow inspect-run ./artifacts/run-001
```

## Key Use Cases

| Workflow | Status | Description |
|----------|--------|-------------|
| **VulnTriage** | ✅ Implemented | Repository vulnerability investigation |
| **DB Incident Analysis** | 🧪 Experimental | Read-only SQL/ETL pipeline investigation |
| **Long-Running Agents** | ✅ Implemented | Checkpoint/resume for multi-step tasks |
| **KV-Cache Evaluation** | ✅ Implemented | Compare cache policies with real metrics |

## Documentation

| Guide | Description |
|-------|-------------|
| [Getting Started](getting-started.md) | Installation, first demo, troubleshooting |
| [Capabilities](capabilities.md) | Implemented/experimental/pending features |
| [Architecture](architecture.md) | System design and component interactions |
| [Checkpoint & Replay](checkpoint-and-replay.md) | State persistence and resume mechanics |
| [AKV Integration](akv-integration.md) | Cache policy configuration and metrics |
| [Use Cases](use-cases.md) | Detailed workflow scenarios |

## CLI Reference

```bash
cacheflow --help                           # Show all commands
cacheflow validate --workflow vulntriage   # Validate workflow DAG
cacheflow run --workflow vulntriage \      # Execute workflow
  --repo <path> --commit <sha> \
  --advisories <path> --out <dir>
cacheflow resume --checkpoint <path>       # Resume from checkpoint
cacheflow benchmark --config <path> \      # Run benchmarks
  --out <dir>
cacheflow analyze-db --schema <schema> \   # DB incident analysis
  --connection <conn-str> --out <dir>
cacheflow inspect-run <run-dir>            # Inspect artifacts
cacheflow capabilities                     # List registered workflows
```

## Links

- **GitHub**: [Solomon216/CacheFlow](https://github.com/Solomon216/CacheFlow)
- **PyPI**: [cacheflow](https://pypi.org/project/cacheflow/)
- **Issues**: [GitHub Issues](https://github.com/Solomon216/CacheFlow/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Solomon216/CacheFlow/discussions)

## License

Apache 2.0 — see [LICENSE](../LICENSE)