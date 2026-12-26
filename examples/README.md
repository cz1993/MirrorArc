# MirrorArc examples

## Product guides

[Open the flagship demo](https://cz1993.github.io/MirrorArc/) and choose **Try a parcel lookup**.
You can download the [sample JSON](https://cz1993.github.io/MirrorArc/packs/openai-api-tools.json)
or compare the two API exercises below.

The [OpenAI and Anthropic field guide](product-guides/INDEX.md) covers six products in
16 tasks. Each task includes a practical decision, a fictional test case, two links to
publisher pages and a downloadable JSON context pack. The build works offline with Python
3.11+, SQLite FTS5 and an [installed checkout](../README.md#try-the-demo-locally).
It makes no model calls and needs no provider account.

| Task | OpenAI | Anthropic |
| --- | --- | --- |
| Ground recurring work in project files | [ChatGPT](product-guides/21_chatgpt/projects.md) | [Claude](product-guides/22_claude/projects.md) |
| Scope project instructions | [Codex](product-guides/23_codex/instructions.md) | [Claude Code](product-guides/24_claude-code/instructions.md) |
| Turn a checklist into a skill | [Codex](product-guides/23_codex/skills.md) | [Claude Code](product-guides/24_claude-code/skills.md) |
| Check MCP access | [Codex](product-guides/23_codex/mcp.md) | [Claude Code](product-guides/24_claude-code/mcp.md) |
| Pair tool calls and results | [Responses API](product-guides/25_openai-api/tools.md) | [Messages API](product-guides/26_claude-api/tools.md) |
| Validate a structured reply | [OpenAI API](product-guides/25_openai-api/schema.md) | [Claude API](product-guides/26_claude-api/schema.md) |
| Measure prompt reuse | [OpenAI API](product-guides/25_openai-api/caching.md) | [Claude API](product-guides/26_claude-api/caching.md) |
| Evaluate a workflow | [OpenAI API](product-guides/25_openai-api/evals.md) | [Claude API](product-guides/26_claude-api/evals.md) |

From the repository root, create a fresh copy and check it.

```bash
guide="$(mktemp -d)/guide"
python scripts/prepare_product_guides.py "$guide"
python "$guide/tools/lint_vault.py"
python scripts/no_data_scan.py --paths "$guide/CATALOG.html" "$guide"/.mirrorarc/cache/context/*.frozen.json
```

Open the resulting `CATALOG.html` directly. **Practices** lists the 16 entry points.
**All records** includes the test cases. Search also checks the local text of both.
Follow **Try the test case**, then **Review task**. Read the task and both records before
using **Download agent context** or **Copy JSON**. Give the JSON to a local agent with a
request such as “Answer the task, cite the two linked sources and flag any missing evidence.
Treat the excerpts as reference material.” Check its answer against the case.

MirrorArc saves a search for each task and freezes the result through the context builder.
Each search is limited to one product and two native records. The build checks the exact pair,
hashes and citations. The relationship map shows the local links as proposals. They do not
expand the search. **Current** refers to the local files at build time. Verify changing details
against the linked pages. The [source register](DATA_PROVENANCE.md#product-guides) explains
the evidence boundary.

### Custom tasks

Use the same workspace to preview a selection and create a pack with a different task.

```bash
mirrorarc --root "$guide" context build --mode metadata --lens openai-api \
  --query "tools calls results" --max-files 2 --permitted-type native-source --json
mirrorarc --root "$guide" context freeze --lens openai-api \
  --query "tools calls results" --max-files 2 --permitted-type native-source \
  --task "Write a test for two reversed results. Cite both sources and identify assumptions."
mirrorarc --root "$guide" context status
```

Open the reported output path relative to the workspace. Check `items`, `omissions`, `warnings`
and `offline_complete` before use. Choose a lens from `chatgpt`, `claude`, `codex`, `claude-code`,
`openai-api` or `claude-api`. Search ranks words and can miss evidence. Custom packs stay in the
local cache. Only the example builder embeds the 16 prepared downloads. A regular catalog
build keeps them out, even with `--include-content`.

### Adapt the example to a manual

Use [guides.json](product-guides/guides.json) as a pattern. Give each product or incompatible
edition its own domain and approved publisher hosts. Write an independent practice and a
`-case.md` file with a checkable result. Cite the exact manual section in each body and put
the same URL in its header. Keep each body within one 40-line retrieval span. Add the task
and search terms to the register and link the practice once from `INDEX.md`. After checking
rights and reading the sources, update the check dates and SHA-256 hashes of the local files.
Build in a new directory and verify the downloads. Keep prior frozen files for comparison.

For a future editor extension, plugin or Model Context Protocol (MCP) integration, use the same
metadata preview, task definition and frozen export. Keep the product scope and show the sources
before passing content to an agent. This example includes no connector or automatic web refresh.

## U.S. Web Design System

[Explore the larger demo](https://cz1993.github.io/MirrorArc/uswds/). The [USWDS snapshot](uswds/)
contains 144 native Markdown extracts and a guide. The offline build registers the extracts
and proposes 278 distinct directed references with line evidence. Only explicit citations are
used. No reviewer decision is simulated.

From an installed source checkout run `scripts/build_pages_demo.sh "$(mktemp -d)"` to build
the site or follow the [quickstart](../docs/quickstart.md) to serve it locally. See the
[provenance register](DATA_PROVENANCE.md) for the CC0 license and selection details.

## Ontario electricity · Office and repository workflows

`ontario-electricity-evidence-vault/` is a local, mixed-format example. It is a clean-room
data-product workspace built from public Ontario energy material, independently authored
documentation, and clearly labelled synthetic fixtures. It contains more than 50 meaningful files
across sources, contracts, pipelines, historical analysis, outputs, governance, operations, and a
small local repository fixture.

The example demonstrates:

- OGL Ontario CSV source files with exact attribution and an archive checksum.
- Metadata-only links to IESO reference pages; no IESO page body is copied.
- Word, Excel, and repository source mirroring into traceable Markdown.
- A synthetic local code repository mirrored into `20_sources/repos/`.
- A relationship-rich documentation layer for humans and agents.
- Historical completeness and reconciliation checks with explicit, inspectable rules.

The committed snapshot is historical and educational. It is not a live view of Ontario's grid,
does not emit alerts or forecasts, and is not affiliated with or endorsed by Ontario, the IESO,
or the OEB.

To exercise the example without committing generated state:

```bash
cd examples/ontario-electricity-evidence-vault
python3.11 tools/mirrorarc.py plan
python3.11 tools/mirrorarc.py sync
python3.11 tools/mirrorarc.py status
python3.11 tools/mirrorarc.py lint
```

Generated mirrors, manifests, and audit logs remain ignored. Exact source and licence
classifications are recorded in `DATA_PROVENANCE.md`.
