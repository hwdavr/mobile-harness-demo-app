# Optional Graphify and jscpd integrations

The [tool registry](registry.yaml) lists the harness tools that need user setup.

Both tools are opt-in and independent. They use the existing source review and Code Quality Fix
workflow. The platform architecture, lint, test and coverage checks still provide the required
harness evidence.

## Graphify

Install a current [Graphify CLI](https://github.com/Graphify-Labs/graphify) separately
(`uv tool install graphifyy`). Use a version that exposes `extract --code-only --out`,
`query --budget` and the desired symbol lookup commands. Set the `enabled` field under
`tools → graphify` to `true` in [registry.yaml](registry.yaml).
The adapter reads the registry with Ruby's standard YAML library. From the harness root:

```sh
python3 harness/scripts/code-intelligence.py --refresh
python3 harness/scripts/code-intelligence.py --literal TreeSearch 'Where are the tree search implementations?'
python3 harness/scripts/code-intelligence.py --scope ios --refresh
python3 harness/scripts/code-intelligence.py --scope ios --mode callers TreeSearch
python3 harness/scripts/code-intelligence.py --scope android --refresh --mode affected TreeSearch
python3 harness/scripts/code-intelligence.py --refresh --export-html
```

The root index spans the checked-out modules. A directory scope maintains a smaller independent
index and limits both retrieval and source fallback to that subtree. Use the root for cross-module
dependencies. A repeat refresh passes the same output directory to Graphify for incremental
extraction. Delete `.scratch/graphify-cache/` to start over. There is no database, hosted service,
or Git hook. Generated build directories are outside the scan. The freshness check uses the
visible file inventory, file metadata and Graphify version. Set `enabled: false` to disable Graphify.
Missing, stale, ambiguous and failed queries fall back to literal `rg`.
Use `--literal` to supply a symbol or other exact anchor for natural-language queries.

Use `--export-html` to write `graph.html` alongside the scope's cached `graph.json`. Open the
printed path in a browser. Add `--refresh` when the index is missing or stale, or `--scope ios`
or `--scope android` for a smaller view. The registry's `tools.graphify.html_node_limit` defaults
to 10,000. Graphify groups nodes into communities when the graph exceeds that limit.

For reuse discovery, compare candidate definitions and their callers. For impact, trace reverse
dependencies, then open the referenced files and find other callers with native search. For
spec–code consistency, search the approved Markdown requirements and shared contracts directly,
then use their symbols as graph anchors. Verify each claim against source and tests. AST matches
are mechanically extracted leads. Graph relationships can be incomplete or inferred. If a
document genuinely needs semantic extraction, use Graphify's optional native workflow separately
with an approved backend and label those results as AI-inferred.

## jscpd

[jscpd](https://jscpd.dev/reference/cli) detects duplicated code locally. Install it with
`npm install -g jscpd@5` and confirm that `jscpd --version` works.

```sh
python3 harness/scripts/lib/duplication.py --platform android
python3 harness/scripts/lib/duplication.py --platform ios
python3 harness/scripts/run-stage-gate.py "$FEATURE_DIR" --stage 'Code Quality Fix' \
  --platform ios --jscpd-report
```

Each run scans one app's production source for its language and writes
`.scratch/jscpd/<platform>/jscpd-report.json`. It prints matching ranges in the terminal.
Review matches against the code and prioritize blocks touched by the current change.

Duplicates are advisory and a scan failure returns nonzero. The optional report runs outside the
stage receipt and works with `--slice` during an explicit Code Quality Fix run. The platform lint,
architecture and coverage checks still run through the existing gates.
