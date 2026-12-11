# VHS tape for CacheFlow demo GIF
# Install: cargo install vhs
# Run: vhs < scripts/demo.tape
# Output: cacheflow-demo.gif

Set TypingSpeed 30
Set FontSize 14
Set Width 100
Set Height 30
Set Theme "dracula"

# Show the repo
Type "ls -la"
Enter
Sleep 500ms

# Install
Type "pip install -e ."
Enter
Sleep 3s

# Validate workflow
Type "cacheflow validate --workflow vulntriage"
Enter
Sleep 2s

# Run demo
Type "cacheflow run --workflow vulntriage --repo ./fixtures/demo_repo --commit HEAD --advisories ./fixtures/advisories.json --out ./artifacts/demo-run"
Enter
Sleep 5s

# Inspect results
Type "cacheflow inspect-run ./artifacts/demo-run"
Enter
Sleep 2s

# Show trace
Type "cat ./artifacts/demo-run/trace.jsonl | head -20"
Enter
Sleep 2s

# Run benchmark
Type "cacheflow benchmark --config benchmarks/workloads/synthetic.yaml --out benchmarks/results"
Enter
Sleep 3s

# Show capabilities
Type "cacheflow capabilities"
Enter
Sleep 1s