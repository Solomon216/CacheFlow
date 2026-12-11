# Contributing to CacheFlow

Thank you for your interest in contributing to CacheFlow! This document provides guidelines for contributing to the project.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Contribution Workflow](#contribution-workflow)
- [Code Quality Standards](#code-quality-standards)
- [Testing Requirements](#testing-requirements)
- [Documentation Standards](#documentation-standards)
- [Design Principles](#design-principles)
- [Adding New Workflows](#adding-new-workflows)
- [Benchmark Contributions](#benchmark-contributions)

## 🤝 Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). By participating, you agree to uphold this code.

## 🚀 Getting Started

1. **Fork** the repository on GitHub
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/YOUR-USERNAME/CacheFlow.git
   cd CacheFlow
   ```
3. **Create a branch** for your changes:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## 🛠️ Development Setup

```bash
# Install in development mode with dev dependencies
pip install -e .[dev]

# Install pre-commit hooks (optional but recommended)
pre-commit install

# Verify installation
cacheflow --help
cacheflow validate --workflow vulntriage
```

## 🔄 Contribution Workflow

1. **Create an issue** (or comment on existing) to discuss the change
2. **Write tests** for new functionality
3. **Implement** your changes following the code style
4. **Run the full test suite** locally:
   ```bash
   pytest tests/ -v
   ruff check cacheflow/ tests/
   ruff format cacheflow/ tests/ --check
   mypy cacheflow/
   ```
5. **Submit a Pull Request** with:
   - Clear title and description
   - Reference to related issue(s)
   - Summary of changes
   - Testing steps performed

## ✅ Code Quality Standards

| Tool | Purpose | Command |
|------|---------|---------|
| **Ruff** | Linting & formatting | `ruff check cacheflow/ tests/` |
| **Ruff Format** | Code formatting | `ruff format cacheflow/ tests/` |
| **MyPy** | Static type checking | `mypy cacheflow/` |
| **Pytest** | Unit testing | `pytest tests/ -v` |

**All checks must pass in CI** before a PR can be merged.

### Type Hints
- All public functions must have type hints
- Use `from __future__ import annotations` for forward references
- Prefer `list[str]` over `List[str]` (Python 3.12+)

### Error Handling
- Use structured exceptions from `cacheflow.errors`
- Never use bare `except:` clauses
- Include actionable error messages

## 🧪 Testing Requirements

### Test Categories

| Category | Marker | Description |
|----------|--------|-------------|
| Unit | (default) | Fast, isolated, CPU-only |
| Integration | `@pytest.mark.integration` | Multi-component tests |
| GPU/AKV | `@pytest.mark.gpu` | Requires live AKV/SGLang server |
| Benchmark | `@pytest.mark.benchmark` | Performance regression tests |

### Running Tests

```bash
# All CPU tests (runs in CI)
pytest tests/ -v

# With coverage
pytest tests/ --cov=cacheflow --cov-report=html

# GPU tests (manual only)
pytest tests/ -m gpu -v
```

### Test Guidelines
- **Every new capability** must have at least one unit test
- **Integration tests** for CLI command changes
- **Fixtures** in `tests/fixtures/` for reusable test data
- **Deterministic** test outputs — no flaky tests

## 📚 Documentation Standards

- **Docstrings** for all public classes/functions (Google style)
- **CLI help text** for new commands/flags
- **Update relevant docs** in `docs/` for new features
- **README.md** for user-facing changes
- **CHANGELOG.md** entry for notable changes

## 🎯 Design Principles

These principles guide all architectural decisions:

1. **Deterministic Scheduling** — DAG node execution order fixed by code, not LLM decisions
2. **Append-Only History** — Messages never mutated/removed from serialized payloads
3. **Protected Messages** — Critical evidence indices never selected for cache dropping
4. **Durable State** — Checkpoints on disk, not in GPU KV cache
5. **Reproducibility First** — Benchmarks produce identical results for identical inputs
6. **Offline-First** — Core functionality works without GPU/AKV server

## 🔧 Adding New Workflows

1. Create workflow module in `cacheflow/examples/your_workflow/`
2. Define DAG in `workflow.py` with validated structure
3. Add CLI command registration in `cacheflow/cli.py`
4. Create fixture data in `fixtures/` if needed
5. Add documentation in `docs/use-cases.md`
6. Add benchmark workload in `benchmarks/workloads/`

### Workflow Template
```python
# cacheflow/examples/your_workflow/workflow.py
from cacheflow.dag import DAG, Node
from cacheflow.tools import register_tool

@register_tool
def your_tool(...):
    ...

def build_dag() -> DAG:
    return DAG(nodes=[
        Node(name="step1", tool="your_tool", ...),
        # ...
    ])
```

## 📊 Benchmark Contributions

We welcome new benchmark workloads:

1. Add YAML config in `benchmarks/workloads/your_workload.yaml`
2. Follow schema in `benchmarks/workloads/synthetic.yaml`
3. Include expected metrics for regression detection
4. Document in `docs/benchmarking.md` (create if needed)

## 🏷️ Release Process

Maintainers handle releases:
1. Update version in `pyproject.toml`
2. Update `CHANGELOG.md`
3. Create GitHub Release with artifacts
4. Publish to PyPI (automated via CI)

## ❓ Questions?

- Open a [GitHub Discussion](https://github.com/Solomon216/CacheFlow/discussions)
- Check existing [Issues](https://github.com/Solomon216/CacheFlow/issues)
- Review [Documentation](https://github.com/Solomon216/CacheFlow/tree/main/docs)

---

**Thank you for contributing to CacheFlow!** 🎉
