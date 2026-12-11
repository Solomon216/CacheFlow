# CLI Reference

Complete reference for the `cacheflow` command-line interface.

## Global Options

```bash
cacheflow [GLOBAL_OPTIONS] COMMAND [COMMAND_OPTIONS]
```

| Option | Description |
|--------|-------------|
| `--help`, `-h` | Show help message and exit |
| `--version` | Show version and exit |
| `--verbose`, `-v` | Enable verbose logging |
| `--config PATH` | Path to config file (default: `~/.cacheflow/config.yaml`) |

---

## Commands

### `validate`

Validate a workflow DAG structure and dependencies.

```bash
cacheflow validate --workflow WORKFLOW_NAME [OPTIONS]
```

| Option | Required | Description |
|--------|----------|-------------|
| `--workflow`, `-w` | Yes | Workflow name (e.g., `vulntriage`) |
| `--config` | No | Path to workflow config YAML |

**Example:**
```bash
cacheflow validate --workflow vulntriage
```

**Exit codes:**
- `0` — Valid
- `1` — Invalid DAG (cycles, missing deps, etc.)
- `2` — Workflow not found

---

### `run`

Execute a workflow end-to-end.

```bash
cacheflow run --workflow WORKFLOW_NAME [OPTIONS]
```

#### Common Options

| Option | Required | Description |
|--------|----------|-------------|
| `--workflow`, `-w` | Yes | Workflow name |
| `--out`, `-o` | Yes | Output directory for artifacts |
| `--resume-from` | No | Checkpoint path to resume from |

#### VulnTriage Options

| Option | Required | Description |
|--------|----------|-------------|
| `--repo` | Yes | Path to repository to analyze |
| `--commit` | Yes | Git commit SHA to analyze |
| `--advisories` | Yes | Path to advisories JSON file |
| `--max-nodes` | No | Maximum DAG nodes to execute (default: all) |

**Example:**
```bash
cacheflow run \
  --workflow vulntriage \
  --repo ./fixtures/demo_repo \
  --commit HEAD \
  --advisories ./fixtures/advisories.json \
  --out ./artifacts/run-001
```

---

### `resume`

Resume a workflow from a checkpoint.

```bash
cacheflow resume --checkpoint PATH [OPTIONS]
```

| Option | Required | Description |
|--------|----------|-------------|
| `--checkpoint`, `-c` | Yes | Path to checkpoint file (`latest.json`) |
| `--out`, `-o` | No | New output directory (default: same as original) |

**Example:**
```bash
cacheflow resume --checkpoint ./artifacts/run-001/latest.json
```

---

### `benchmark`

Run benchmark workloads and generate reports.

```bash
cacheflow benchmark --config PATH --out PATH [OPTIONS]
```

| Option | Required | Description |
|--------|----------|-------------|
| `--config`, `-c` | Yes | Path to benchmark config YAML |
| `--out`, `-o` | Yes | Output directory for results |
| `--repetitions`, `-r` | No | Number of repetitions per workload (default: 1) |
| `--mode` | No | Benchmark mode: `b0` (baseline), `b2` (cacheflow) |

**Example:**
```bash
cacheflow benchmark \
  --config benchmarks/workloads/synthetic.yaml \
  --out benchmarks/results \
  --repetitions 5
```

**Outputs:**
- `metrics.json` — Per-run metrics
- `trace.jsonl` — Execution traces
- `report.md` — Human-readable summary
- `aggregate.csv` — Cross-run aggregation

---

### `analyze-db`

Run database incident investigation workflow.

```bash
cacheflow analyze-db --schema NAME --connection STRING --out PATH [OPTIONS]
```

| Option | Required | Description |
|--------|----------|-------------|
| `--schema`, `-s` | Yes | Schema name (e.g., `demo`) |
| `--connection`, `-c` | Yes | SQLAlchemy connection string |
| `--out`, `-o` | Yes | Output directory |
| `--read-only` | No | Enforce read-only transaction (default: true) |

**Example:**
```bash
cacheflow analyze-db \
  --schema demo \
  --connection "sqlite:///:memory:" \
  --out ./artifacts/db-demo
```

---

### `inspect-run`

Inspect artifacts from a previous run.

```bash
cacheflow inspect-run RUN_DIR [OPTIONS]
```

| Option | Required | Description |
|--------|----------|-------------|
| `RUN_DIR` | Yes | Path to run artifacts directory |
| `--format` | No | Output format: `text`, `json`, `summary` (default: `text`) |

**Example:**
```bash
cacheflow inspect-run ./artifacts/run-001
cacheflow inspect-run ./artifacts/run-001 --format json
```

---

### `capabilities`

List registered workflows and their capabilities.

```bash
cacheflow capabilities [OPTIONS]
```

| Option | Required | Description |
|--------|----------|-------------|
| `--workflow`, `-w` | No | Filter by workflow name |
| `--format` | No | Output format: `table`, `json` (default: `table`) |

**Example:**
```bash
cacheflow capabilities
cacheflow capabilities --workflow vulntriage --format json
```

---

### `test-offline`

Run offline validation tests (no AKV server required).

```bash
cacheflow test-offline [OPTIONS]
```

| Option | Required | Description |
|--------|----------|-------------|
| `--workflow`, `-w` | No | Specific workflow to test |
| `--verbose`, `-v` | No | Verbose output |

**Example:**
```bash
cacheflow test-offline
cacheflow test-offline --workflow vulntriage --verbose
```

---

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `CACHEFLOW_CONFIG` | Config file path | `~/.cacheflow/config.yaml` |
| `CACHEFLOW_LOG_LEVEL` | Log level (`DEBUG`, `INFO`, `WARNING`, `ERROR`) | `INFO` |
| `CACHEFLOW_AKV_ENDPOINT` | AKV/SGLang server endpoint | (required for live mode) |
| `CACHEFLOW_MODEL_ID` | Model ID for live execution | (required for live mode) |

---

## Configuration File

Example `~/.cacheflow/config.yaml`:

```yaml
# CacheFlow user configuration
defaults:
  workflow: vulntriage
  out_dir: ./artifacts
  log_level: INFO

akv:
  endpoint: http://localhost:8000
  model_id: meta-llama/Llama-3.1-8B-Instruct
  timeout: 300

benchmark:
  default_repetitions: 3
  output_format: [json, csv, md]

cache_policy:
  protected_message_types:
    - verdict
    - evidence
    - cross_check
  retention_window: 1000
  reposition_interval: 50
```

---

## Exit Codes

| Code | Meaning |
|------|---------|
| `0` | Success |
| `1` | General error |
| `2` | Invalid arguments / usage |
| `3` | Workflow validation failed |
| `4` | Checkpoint not found / invalid |
| `5` | AKV connection error |
| `6` | Benchmark configuration error |

---

## Examples

### Full VulnTriage Pipeline
```bash
# 1. Validate
cacheflow validate --workflow vulntriage

# 2. Run
cacheflow run \
  --workflow vulntriage \
  --repo /path/to/target/repo \
  --commit abc1234 \
  --advisories /path/to/advisories.json \
  --out ./artifacts/run-$(date +%s)

# 3. Inspect
cacheflow inspect-run ./artifacts/run-XXXXX --format summary

# 4. Resume if interrupted
cacheflow resume --checkpoint ./artifacts/run-XXXXX/latest.json
```

### Benchmark Comparison
```bash
# Baseline (no cacheflow policy)
cacheflow benchmark \
  --config benchmarks/workloads/synthetic.yaml \
  --out results/b0 \
  --mode b0 \
  --repetitions 10

# With CacheFlow policy
cacheflow benchmark \
  --config benchmarks/workloads/synthetic.yaml \
  --out results/b2 \
  --mode b2 \
  --repetitions 10

# Compare
diff results/b0/aggregate.csv results/b2/aggregate.csv
```

---

## See Also

- [Getting Started](getting-started.md)
- [Architecture](architecture.md)
- [AKV Integration](akv-integration.md)
- [Use Cases](use-cases.md)