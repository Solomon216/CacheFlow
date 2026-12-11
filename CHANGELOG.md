# Changelog

All notable changes to CacheFlow will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Comprehensive README with badges, problem/solution table, architecture diagram
- Enhanced pyproject.toml with 18 search keywords and project URLs
- Detailed CONTRIBUTING.md with development workflow and design principles
- GitHub Actions CI with lint, type-check, multi-Python testing, and build validation
- Dependabot configuration for automated dependency updates
- Issue templates (bug report, feature request, question)
- Pull request template with checklist
- mkdocs.yml for GitHub Pages documentation site
- Documentation: index.md, cli-reference.md
- Promotion kit with social media templates
- Visibility strategy document
- Demo scripts (VHS tape, quick_demo.py)

### Changed
- Improved bug report and feature request templates
- Enhanced CI workflow with ruff, mypy, and build validation

---

## [0.1.0] - 2026-12-11

### Added
- Initial release of CacheFlow
- Deterministic DAG orchestration engine
- AKV-aware cache policy control (drop_message, reposition, protected indices)
- Checkpoint and replay system with atomic writes
- Append-only message history with trace.jsonl logging
- VulnTriage workflow for repository vulnerability investigation
- DB Incident Analysis workflow (experimental)
- Benchmark framework with synthetic workloads
- CLI commands: validate, run, resume, benchmark, analyze-db, inspect-run, capabilities, test-offline
- Offline-first development (no GPU/AKV required for core functionality)
- Structured outputs: Markdown reports, JSON, CSV aggregates
- Comprehensive documentation (getting-started, capabilities, architecture, checkpoint-and-replay, akv-integration, use-cases)
- Apache 2.0 license
- Code of Conduct (Contributor Covenant)
- Basic CI with Python 3.12 testing

---

## Release Process

1. Update version in `pyproject.toml`
2. Update this CHANGELOG.md with release notes
3. Create GitHub Release with tag `v{version}`
4. CI automatically builds and publishes to PyPI on tag push
5. Update documentation site via GitHub Pages deploy

---

## Versioning Scheme

- **MAJOR**: Breaking changes to public API, CLI, or workflow contracts
- **MINOR**: New features, workflows, backward-compatible enhancements
- **PATCH**: Bug fixes, documentation, dependency updates, CI improvements

Pre-releases use `-alpha`, `-beta`, `-rc` suffixes.