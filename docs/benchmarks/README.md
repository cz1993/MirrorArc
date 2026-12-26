# Does MirrorArc reduce documentation lookups?

[Summary tables](RESULTS.md) · [Every pair by round](ROUNDS.md) · [Session counters](measurements.json) · [Tickets, keys and sources](tasks.json)

Explore [web only versus MirrorArc](https://cz1993.github.io/MirrorArc/benchmarks/) or
[compare the two most recent MCP builds](https://cz1993.github.io/MirrorArc/benchmarks/?compare=builds).

**In 160 live sessions, native web calls fell from 300 to 100 with MirrorArc, a 66.7% reduction.** On 16 repeated tasks, calls fell from 234 to 70. On four new tasks, they fell from 66 to 30. MirrorArc also fetched publisher indexes and guides. Those requests are excluded from the native web count.

The **Selection** build ran on 26 December 2026 UTC. Each client ran each ticket twice in both modes. The [full history](RESULTS.md#every-saved-round) contains 544 sessions across 34 rounds and seven builds.

[![Native web calls, uncached tokens, time and strict checks across 80 matched pairs](overview.svg)](RESULTS.md#selection-compared-with-web-only)

## Previously tested and new tasks

Read web only → web plus MirrorArc. Strict checks and native web calls are totals. Uncached tokens include output and separately reported helper work. Time and tokens are means per session.

| Task set · client | Strict checks | Web calls | Uncached tokens | Elapsed time |
|---|---:|---:|---:|---:|
| 16 repeated · Codex | 256/256 → 256/256 | 99 → 37 | 7,535 → 5,401 (−28.3%) | 19.70 → 16.17 (−18.0%) |
| 16 repeated · Claude Code | 248/256 → 232/256 | 135 → 33 | 64,640 → 20,544 (−68.2%) | 17.27 → 9.58 (−44.5%) |
| 4 new · Codex | 64/64 → 64/64 | 31 → 17 | 7,490 → 9,035 (+20.6%) | 22.61 → 19.79 (−12.5%) |
| 4 new · Claude Code | 56/64 → 64/64 | 35 → 13 | 74,627 → 39,490 (−47.1%) | 19.26 → 13.66 (−29.1%) |
| All 20 · Codex | 320/320 → 320/320 | 130 → 54 | 7,526 → 6,128 (−18.6%) | 20.28 → 16.89 (−16.7%) |
| All 20 · Claude Code | 304/320 → 296/320 | 170 → 46 | 66,637 → 24,333 (−63.5%) | 17.67 → 10.40 (−41.2%) |

**Accuracy.** Codex passed every strict check. Claude Code scored 304/320 with web tools alone and 296/320 with MirrorArc. Five replies had prose before otherwise correct JSON. Two were controls and three used MirrorArc. All five earned zero under the frozen rule. For each of those five replies, the answer arrays matched the key exactly after isolating the JSON. This trial shows a formatting difference, with no observed increase in factual accuracy. [Inspect the affected sessions](RESULTS.md#answers-below-full-credit).

**Time and tokens.** Codex used fewer uncached tokens in 29 of 40 pairs and finished sooner in 28. Claude Code did so in 36 and 35 pairs, respectively. Claude Code’s main model used 23.8% fewer uncached tokens. The larger 63.5% drop includes separately reported helpers. A single slow web call or cache hit can move a two-run average. These figures describe this trial.

### What the new tasks exposed

The first packages matched 26/32 reference pages and 80/128 target terms. Three of four workflow-control packages missed both guides. The selected alternatives included enterprise administration, project instructions and an SDK. All other new tickets had both intended guides in every first package. Fifteen of the sixteen enabled sessions on new tasks still used the web.

Codex finished sooner in seven of eight new pairs but used more uncached tokens in five. Workflow controls and fast routing cost 42.8% and 41.4% more respectively. In round one, mean main input fell 16.3% but its cache-read share fell from 93.7% to 89.1%. Uncached tokens rose 41.8%. In round two, the increase was 0.9%. [Cache and per-round results](RESULTS.md#cache-reads-by-round) show why a shorter input alone is insufficient.

### Lessons from the two rounds

| Set | First round | Second round |
|---|---|---|
| Original | Both clients passed every check. Enabled sessions made five web calls. | Five calls again. Codex token savings dropped from 51.5% to 20.1%. |
| Transfer | A web-only Claude Code error-routing reply failed strict formatting. | All checks passed. Batch recovery needed a second Claude Code package and Codex missed one reference page. |
| Adapters | Claude Code made a second image request and prefaced its answer. | Its image reply had another preface. Both clients answered rate-limit questions with no native call in the enabled sessions. |
| Integrations | All webhook headers were present. Both clients still used web tools. | Both clients selected an alternate connector page. A follow-up Claude Code request found no matches. |
| Operations | Both clients lost guide coverage on the workflow task. | Codex found both workflow guides, Claude Code still missed them. A web-only sandbox reply failed strict formatting. |

The next retrieval priority is to distinguish workflow documentation from administration and SDK pages. A separate evidence issue remains when the right page contains both HTTP headers and an associated JSON field. These results should inform future development. New transfer claims will need a fresh task set.

## What happened on webhooks?

[Compare the webhook builds](https://cz1993.github.io/MirrorArc/benchmarks/?compare=builds&task=webhooks) or
[check the web-only baseline](https://cz1993.github.io/MirrorArc/benchmarks/?task=webhooks).

Both agents passed every answer check with and without MirrorArc. The first package in each enabled session included both reference pages and all six requested header names. This doubles the previous live result from 12/24 to 24/24 header matches. The packages still missed the standalone JSON field `id` in the expected Anthropic excerpts. Every enabled session made two native web calls.

| Agent | Strict checks | Web calls | Mean uncached tokens | Mean seconds |
|---|---:|---:|---:|---:|
| Codex | 16/16 → 16/16 | 6 → 4 | 6,816 → 4,610 (−32.4%) | 18.07 → 20.12 (+11.3%) |
| Claude Code | 16/16 → 16/16 | 10 → 4 | 77,196 → 35,178 (−54.4%) | 17.17 → 14.90 (−13.2%) |

The [webhook and lifecycle checks](RESULTS.md#webhook-and-lifecycle-evidence) compare the earlier build, the controlled replay and the new live sessions. On the separate lifecycle task, coverage in complete table rows rose from 15/32 to 22/32 target events in live runs. One package flagged an oversized row. With the old queries held fixed, coverage stayed at 15/32.

## Did the new build outperform the previous one?

On the 16 repeated tasks, the **first live packages** found 122/128 reference pages and 442/496 target terms, up from 114 pages and 421 terms. Webhook calls in MCP sessions fell from 13 to 8. Across all 16 tasks the two agents together made **70 web calls, up from 63**. The ranking change helped webhook coverage without eliminating other lookup needs.

| Agent with MCP, Tables → Selection | Strict checks | Web calls | Mean uncached tokens | Mean seconds |
|---|---:|---:|---:|---:|
| Codex | 256/256 → 256/256 | 29 → 37 | 7,938 → 5,401 | 15.18 → 16.17 |
| Claude Code | 256/256 → 232/256 | 34 → 33 | 21,686 → 20,544 | 9.27 → 9.58 |

Both clients used fewer uncached tokens and took longer on average than in the previous MCP runs. Three Claude Code answers failed strict output formatting. The [build comparison](RESULTS.md#tables-mcp--selection-mcp) includes model, cache, query and network variation. Only the fixed-request replay holds retrieval inputs constant.

## Did the ranker pick better pages?

The earlier webhook packages all found the OpenAI guide and missed Anthropic’s organization guide. The new ranker uses the task to qualify a short query and recognizes a feature even when the publisher appends a preview label. Try the [webhook example](../DOCS_MCP.md#distinguish-a-guide-from-an-endpoint).

We replayed the [64 first requests from Tables](selection-replay.json) with the original publisher files, queries, scopes and budgets. The earlier installed build reproduced the recorded guide, term, byte and passage counts on every request. The new build improved term coverage on ten requests. None lost matches. No agent ran during replay.

| Fixed-request measure | Tables | Selection |
|---|---:|---:|
| Reference pages | 114/128 | 126/128 |
| Terms in reference excerpts | 421/496 | 460/496 |
| Webhook guides | 4/8 | 8/8 |
| Webhook header names | 12/24 | 24/24 |
| Total bytes of agent-facing text | 182,159 | 186,145 |
| Passages | 322 | 331 |

Ten requests gained reference pages, 54 stayed level and none lost pages. The two outstanding page misses involved remote MCP connectors. The additional evidence cost 2.2% more text by byte count. Bytes do not measure model tokens. The [full replay tables](RESULTS.md#replay-of-fixed-requests) separate the effects by task set.

## Which build was measured?

The **Selection** wheel used in the 160 live sessions has SHA-256 `ff94549694a6c01c2167680ba0b451a9d6519f1dff07e4110412f8f41bf74927`. It changed the page ranker. The two-source limit, 4,000-token estimate, passage selection and response format were unchanged.

The Tables wheel used for the earlier 128 live sessions has SHA-256 `8696fb75a634815a95f8016383f1aaacc9c187b900a0395c96369c954c0cdb21`. The subsequent fix for dotted header names and oversized rows produced wheel `3667857cbb65cdbe251914834001224b8200feb758ef6b8f34bed643eb56934e`. With the original source bytes, requests and timestamps all 64 serialized packages and agent text responses matched byte for byte. The fix received no separate live scores.

## What we tested

Each synthetic engineering ticket asks four questions about OpenAI and four about Anthropic. The agent returns a single JSON object with its answers and source URLs. Every task has the same scoring weight. Open the [exact prompts, answer keys, reference URLs and content hashes](tasks.json) to inspect the questions.

| Set | Four tickets | How to interpret it |
|---|---|---|
| Original | Parallel tool results, batch sizing, project instructions, prompt caching | All seven builds ran these tasks. They informed earlier retrieval work. |
| Transfer | Streaming events, PDF inputs, API errors, interrupted batch recovery | New for Compact. The Coverage build used these failures during development. |
| Adapters | Image inputs, structured JSON, web-search citations, rate-limit headers | New for Coverage. The rate-limit failure informed Tables. The archived ID remains `heldout`. |
| Integrations | Webhook headers, lifecycle hook events, remote MCP configuration, deferred tool discovery | New for Tables. Webhook misses informed Selection. |
| Operations | Sandbox results, conversation compaction, reusable workflow controls, fast request routing | An independent author froze these prompts, keys and order before the ranking changes. Both repetitions were held out from tuning. |

For a new task, the first repetition measures first exposure in this experiment. The second checks consistency. A held-out ticket can still be familiar to a model. There are 20 tasks and 160 distinct answer fields in the latest trial. Repetitions and client comparisons reuse those fields.

## How to read a comparison

- **Web only.** The agent has its native web tools and no MirrorArc connection.
- **Web plus MirrorArc.** The same prompt asks for one context package first, with both publishers, up to two sources and a 4,000-token estimate. The agent may search the documentation index and use web tools to fill gaps. Extra calls and retries remain in the totals.
- **Match each pair** by build, agent, task and repetition. Each round contains 16 fresh CLI sessions. The second round reverses the first round’s order within each agent. Clients can run concurrently. Sessions within each client run sequentially.
- **Prefer the paired control** when asking whether enabling MirrorArc helped. Comparing two MCP builds also reflects changes in model behavior, query wording, available search results, cache hits and machine load.

### Measurements

| Measure | Definition |
|---|---|
| Strict score | Eight fields per reply. Match identifiers case-sensitively after trimming spaces and backticks. Accept integer strings with optional thousands separators. A single Markdown fence is tolerated. An invalid reply earns zero. A JSON object preceded by commentary also earns zero. Missing, null and incorrect fields earn zero individually. Source URL matches are separate. |
| Uncached tokens | Main input including writes, minus cache reads, plus output and separately reported uncached helper usage. A reasoning subset and the package budget are never added. Codex returns a single turn total. Claude Code reports additional models separately. Compare each client to itself. Token counts do not establish price. |
| Elapsed time | Process launch through exit, including MCP startup, publisher fetches, model work, native web calls and retries. The deadline was 210 seconds. Network latency and background tests can affect timing. |
| Native web calls | Count web-tool events, including opening a page or finding text within it. MirrorArc also fetches live publisher indexes and selected pages. Those network requests are excluded from this measure. |
| Guide coverage | Count expected page URLs in the **first** package of an enabled session. A valid alternate page can miss this check. |
| Term coverage | Search that guide’s exact excerpts for each target. For original tasks use the published case-insensitive patterns. The other tasks use case-sensitive answer strings bounded by characters other than letters, digits, underscores or hyphens. A match can lack context. It does not prove that a claim is supported. |

The supplementary **publisher terms** count applies the same checks to all excerpts in that first package from the expected publisher, including alternate URLs. This diagnostic was added after reviewing retrieval misses. It leaves all original scores and guide counts in place.

The original batch and tool-call tickets have six textual checks each. Their other answers require either a calculation or an identifier from the prompt. The other tickets have eight textual checks. The package diagnostics and final answer score measure different things. The latter includes the agent’s knowledge and any subsequent web work.

## Experiment history

| Build | Change under test |
|---|---|
| Original | One long passage per source. |
| Retrieval | Keep both publishers in comparisons. Retrieve separate passages for distinct facts. |
| Refined | Respect each product, reduce the influence of model version numbers, and drop secondary passages before whole sources under budget pressure. |
| Compact | Present one short text view. Keep the full export in the same MCP response for the host. |
| Coverage | Rank named features and documentation sections. Look for status definitions, field names and independent limits within the same byte budget. |
| Tables | Keep pipe-table rows intact. Match HTTP field names and include column headings as separate evidence when space allows. |
| Selection | Use qualified feature names, overview paths and product scope to rank pages. Leave passage limits unchanged. |

## What changed in retrieval

A short query may omit part of a feature name. The ranker can use the rest of the name from the task when the query also identifies the topic. It can use a page path when the title is “Overview” and ignore a trailing release label such as “(beta)” when ranking. It keeps the original title and URL in the citation. For an example, see [guide and endpoint searches](../DOCS_MCP.md#distinguish-a-guide-from-an-endpoint).

A heading and a distant table row can each have their own source range and hash. Consecutive rows stay together while they fit in one passage. The server can report a matching row that is too long to quote intact. For HTTP headers, retrieval ignores case and distinguishes complete names from other fields that share a prefix. The cited text keeps its original spelling. The recent builds use the same two-source, 4,000-token estimate in the benchmark. A page can supply up to four passages of at most 640 characters each, with a combined limit of 1,920 characters per page.

### Earlier table retrieval experiment

The [Tables replay](table-replay.json) used the first package request from each of 48 enabled Coverage sessions. We verified the publisher indexes and selected pages against the saved SHA-256 hashes and reused the same tasks, queries and budgets. No model ran. This measures retrieval for a fixed request. Live sessions let the agent write new requests.

| Replayed set | Expected guide URLs | Target terms | Agent text, bytes |
|---|---:|---:|---:|
| Original | 32 → 32 of 32 | 112 → 112 of 112 | 43,515 → 43,515 |
| Transfer | 29 → 29 of 32 | 110 → 110 of 128 | 46,068 → 44,909 |
| Adapters | 24 → 24 of 32 | 65 → 91 of 128 | 43,209 → 45,804 |

All 26 additional matches came from rate-limit headers. The four header requests grew from 8,876 to 11,864 bytes of text across both agents, a 33.7% increase. The [earlier Compact to Coverage replay](replay.json) and [all comparison tables](RESULTS.md#replay-of-fixed-requests) remain available.

### Check the actual rows

The [rate-limit check](header-rows.json) requires one cited range to cover the whole original row that defines each target field on the correct reference page. A column heading counts only when its names and alignment rule appear together. The checker used original page hashes and character offsets, independently of the selector. It applied the same rule to saved Coverage packages, the replay and fresh Tables packages.

The [Tables](integration-evidence.json) and [Selection](selection-evidence.json) diagnostics examine the Integrations tickets. For webhooks, count the three requested header names in the excerpts for each reference page. For lifecycle hooks, count an event only when an excerpt contains its full row from the first lifecycle summary table. The pinned OpenAI rows are on lines 26, 27 and 29, with two events on line 26. The Anthropic rows are on lines 46, 50, 51 and 59. An alternate table can still provide useful evidence. These checks leave the answer scores unchanged.

## Reproduce the tables

Run from the repository root with Python 3.11 or later. The script uses the standard library, makes no network requests and invokes no agents.

```sh
python scripts/report_docs_mcp.py --check
python scripts/report_docs_mcp.py
```

The first command verifies the paired design, prompt hashes, counter ranges and generated files. The second rebuilds the [summary tables](RESULTS.md), [individual rounds](ROUNDS.md) and [chart](overview.svg). Each object in [measurements.json](measurements.json) under `rounds` records one build, set, repetition, checksum of the local round record and its sessions. Each row has a ticket ID, client, condition, order, score, main token counts, uncached helper tokens, elapsed milliseconds, web calls, returned packages and first-package coverage. The `prefix` flag identifies a failed reply whose JSON suffix independently matched all eight expected fields. That check never changes its score.

The report publishes numeric observations from synthetic work and original task definitions. It excludes raw agent output, session IDs, user configuration, publisher text, binaries and private vault data. SHA-256 values identify the measured wheels, source pages, prompts, protocols and private round records. They support comparison with retained originals. The public counters reproduce the tables but cannot independently regrade private transcripts.

### Score a new answer locally

Save just the agent’s final response in a local file outside the repository. Pass the set and task IDs from [tasks.json](tasks.json). For example, to grade a batch-sizing response, run the following command.

```sh
python scripts/report_docs_mcp.py --score original batches < /path/to/answer.txt
```

The scorer prints the number of correct fields out of eight. It discards the input after scoring. It does not assess citation quality or prove that an agent used the documentation.

## Repeat the live comparison

1. Install the [documentation MCP](../DOCS_MCP.md) in an isolated environment. Verify public source hashes against the Markdown pages at the reference URLs with `.md` appended. If a page changes, review its key and start a new series.
2. Use Codex CLI 0.180.0 and Claude Code 2.1.357 at medium effort. Codex requested `gpt-6.3-astra`. The recorded stream did not independently identify the served Codex model. Claude Code requested `sonnet` and reported `claude-sonnet-5-6`.
3. For each condition, use a fresh empty directory and session, the exact prompt and the recorded per-agent order. Give the model only the prompt. Keep the keys and reference pages outside the session. Disable local file use, shell work, unrelated MCP tools and delegation for these tickets. Check tool events for adherence.
4. Record CLI usage, wall time, web events and the returned package before scoring. Keep unsuccessful outcomes. Do not repeat a bad answer to improve the reported score. Live reruns consume the client accounts’ quota and will vary.

This experiment measures public developer-documentation assistance. It does not assess raw Office ingestion, private knowledge bases, long coding projects or production latency. The [agent-readiness benchmark](../AGENT_READINESS_BENCHMARK.md) describes a separate private-vault comparison.
