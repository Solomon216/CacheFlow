# CacheFlow

[![Python Version](https://img.shields.io/badge/python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)](LICENSE)
[![PyPI](https://img.shields.io/pypi/v/cacheflow.svg)](https://pypi.org/project/cacheflow/)
[![Build Status](https://img.shields.io/github/actions/workflow/status/Solomon216/CacheFlow/ci.yml?branch=main)](https://github.com/Solomon216/CacheFlow/actions)
[![Code Coverage](https://img.shields.io/codecov/c/github/Solomon216/CacheFlow)](https://codecov.io/gh/Solomon216/CacheFlow)
[![Stars](https://img.shields.io/github/stars/Solomon216/CacheFlow?style=social)](https://github.com/Solomon216/CacheFlow/stargazers)
[![Forks](https://img.shields.io/github/forks/Solomon216/CacheFlow?style=social)](https://github.com/Solomon216/CacheFlow/fork)

**CacheFlow** is a Python runtime for **deterministic, auditable execution of long-running AI workflows** with **AKV-aware KV-cache management**, checkpointing, replay, and benchmark-driven evaluation.

> **Key Differentiator**: Unlike traditional agent frameworks, CacheFlow enforces deterministic DAG execution order, protects critical messages from cache eviction, and provides full checkpoint/replay capability — making AI workflows reproducible, traceable, and cost-efficient.

## 🎯 What Problems Does CacheFlow Solve?

| Pain Point | CacheFlow Solution |
|------------|-------------------|
| 🔄 **Non-deterministic agent execution** | Enforced DAG scheduling with validated execution order |
| 💾 **KV-cache bloat & cost explosion** | AKV-aware cache policies with protected message retention |
| 🔁 **Inability to resume interrupted workflows** | Atomic checkpoints at every boundary with full state restore |
| 📊 **No reproducible benchmarking** | Built-in benchmark framework with synthetic & real workloads |
| 🔍 **Lost execution history & audit trail** | Append-only message tracking + trace.jsonl for full replay |

## 🚀 Quick Start

```bash
# Install
pip install -e .

# Validate built-in vulnerability triage workflow
cacheflow validate --workflow vulntriage

# Run demo on fixture repository
cacheflow run \
  --workflow vulntriage \
  --repo ./fixtures/demo_repo \
  --commit HEAD \
  --advisories ./fixtures/advisories.json \
  --out ./artifacts/run-001

# Inspect results
cacheflow inspect-run ./artifacts/run-001
cat ./artifacts/run-001/trace.jsonl
```

## ✨ Core Features

- **🎯 Deterministic DAG Orchestration** — Execution order fixed by code, not LLM decisions
- **🛡️ AKV Cache Policy Control** — Explicit `drop_message`/`reposition` with protected evidence
- **⏪ Checkpoint & Replay** — Resume from any boundary; duplicate side-effect prevention
- **📈 Benchmark Framework** — Synthetic trajectories, VulnTriage fixtures, recovery workloads
- **🔌 Offline-First Development** — Full validation without GPU/AKV server
- **📋 Structured Outputs** — Markdown reports, JSON traces, CSV aggregates

## 📦 Use Cases

| Workflow | Description | Status |
|----------|-------------|--------|
| **VulnTriage** | Repository vulnerability investigation with deterministic file tools | ✅ Implemented |
| **DB Incident Analysis** | Read-only SQL/ETL pipeline investigation | 🧪 Experimental |
| **Long-Running Agent Workflows** | Checkpoint/resume for interrupted multi-step tasks | ✅ Implemented |
| **KV-Cache Policy Evaluation** | Compare cache policies (B0 vs B2) with real metrics | ✅ Implemented |

## 🏗️ Architecture

```
┌─────────────────┐     ┌──────────────────────┐
│   DAG Engine    │ ──▶ │  Workflow State      │
│  (Deterministic)│     │  Checkpoint/Replay   │
└────────┬────────┘     └──────────┬───────────┘
         │                         │
         ▼                         ▼
┌─────────────────┐     ┌──────────────────────┐
│ Tool Execution  │ ──▶ │  Cache Decision      │
│ (Repository)    │     │  Logic (AKV)         │
└────────┬────────┘     └──────────┬───────────┘
         │                         │
         ▼                         ▼
┌─────────────────┐     ┌──────────────────────┐
│  Trace Logger   │     │  Benchmark/Reports   │
└─────────────────┘     └──────────────────────┘
```

## 📚 Documentation

| Guide | Description |
|-------|-------------|
| [Getting Started](docs/getting-started.md) | Installation, first demo, troubleshooting |
| [Capabilities](docs/capabilities.md) | Implemented/experimental/pending features |
| [Architecture](docs/architecture.md) | System design and component interactions |
| [Checkpoint & Replay](docs/checkpoint-and-replay.md) | State persistence and resume mechanics |
| [AKV Integration](docs/akv-integration.md) | Cache policy configuration and metrics |
| [Use Cases](docs/use-cases.md) | Detailed workflow scenarios |

## 🛠️ CLI Reference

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

## 🤝 Contributing

Contributions welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on:
- Code style and testing requirements
- Adding new workflows or cache policies
- Benchmark workload contributions
- Documentation improvements

## 🔒 Security

See [SECURITY.md](SECURITY.md) for vulnerability reporting. We take security seriously.

## 📄 License

Apache 2.0 — see [LICENSE](LICENSE) for details.

## 🌟 Support CacheFlow

If you find CacheFlow useful, please consider:
- ⭐ **Starring** this repository
- 🍴 **Forking** for your own experiments
- 🐛 **Reporting issues** or requesting features
- 📝 **Contributing** code, docs, or benchmarks

---

**Keywords**: `dag` `agent` `akv` `kv-cache` `deterministic` `checkpoint` `replay` `benchmark` `ai-workflow` `orchestration` `vulnerability-triage` `database-incident` `sglang`