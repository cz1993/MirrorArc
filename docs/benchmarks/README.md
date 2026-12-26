# Does MirrorArc reduce documentation lookups?

[Summary tables](RESULTS.md) · [Every pair by round](ROUNDS.md) · [Session counters](measurements.json) · [Tickets, keys and sources](tasks.json)

Explore [web only versus MirrorArc](https://cz1993.github.io/MirrorArc/benchmarks/) or
[compare the two most recent MCP builds](https://cz1993.github.io/MirrorArc/benchmarks/?compare=builds).

**Across 192 sessions, native web calls fell from 370 to 119, a 67.8% reduction.** On 20 repeated tasks, calls fell from 303 to 91. On the four new tasks, they fell from 67 to 28. These totals exclude MirrorArc’s own requests to publisher indexes and guides.

The **Fields** trial ran on 26 December 2026 UTC. Both agents ran each task twice in each mode. The [full history](RESULTS.md#every-saved-round) now covers 736 sessions across 46 rounds and eight builds.

[![Web calls, uncached tokens, time and strict checks for 96 matched pairs](overview.svg)](RESULTS.md#fields-compared-with-web-only)

## Previously tested and new tasks

Read web only → web plus MirrorArc. Checks and web calls are totals. Tokens include output and separately reported helper usage. Time covers the entire CLI session.

| Tasks · agent | Strict checks | Web calls | Mean uncached tokens | Mean time |
|---|---:|---:|---:|---:|
| 20 repeated · Codex | 320/320 → 320/320 | 125 → 52 | 7,938 → 7,282 (−8.3%) | 20.23 s → 16.39 s (−19.0%) |
| 20 repeated · Claude Code | 304/320 → 320/320 | 178 → 39 | 71,882 → 25,114 (−65.1%) | 19.57 s → 10.00 s (−48.9%) |
| 4 new · Codex | 64/64 → 64/64 | 27 → 13 | 8,137 → 5,924 (−27.2%) | 20.02 s → 18.37 s (−8.3%) |
| 4 new · Claude Code | 64/64 → 64/64 | 40 → 15 | 74,348 → 31,602 (−57.5%) | 20.45 s → 12.81 s (−37.3%) |
| All 24 · Codex | 384/384 → 384/384 | 152 → 65 | 7,971 → 7,056 (−11.5%) | 20.19 s → 16.72 s (−17.2%) |
| All 24 · Claude Code | 368/384 → 384/384 | 218 → 54 | 72,293 → 26,195 (−63.8%) | 19.72 s → 10.47 s (−46.9%) |

**Accuracy.** Both agents passed every check with MirrorArc. The entire difference came from [two web-only Claude Code replies](RESULTS.md#answers-below-full-credit). Each had an introductory sentence before eight correct JSON values. Both scored zero under the frozen rule. This run shows a difference in format compliance. It provides no evidence of fewer incorrect facts.

All 96 enabled sessions returned a first package. Agents still used native web tools in 66 of them. Claude Code made four additional package requests. Three returned packages and one found no matches. All attempts count toward time and token usage. We verified 481 cited passages in 99 packages against the publisher files. One package reported a table row too large to include.

**Variation between runs.** Codex used fewer uncached tokens in 27/48 pairs and finished sooner in 34/48. Claude Code did so in 48/48 and 45/48 pairs. Claude Code’s main model recorded a 35.9% decrease in uncached tokens. Including reported helpers, the decrease was 63.8%. A single slow lookup or cache hit can shift a two-run mean.

### What the new tasks exposed

Both clients scored 64/64 in each mode on the four new API tasks. MirrorArc reduced native web calls from 67 to 28. In 14 of 16 enabled sessions, the agent still checked the web.

The first packages contained 21/32 expected pages and 72/128 target terms. Programmatic function dispatch accounted for 8/8 pages and 30/32 terms. Conversation history accounted for just 3/8 pages and 6/32 terms. All four history packages selected the Anthropic page on mid-conversation system messages instead of the general Messages guide. Counting alternate pages from the right publisher raised history coverage to 19/32 terms. A term can still describe a different object.

The previous wheel produced identical packages on all 16 of these requests. The lower web use, time and token totals measure the effect of enabling MirrorArc. This replay found no additional retrieval benefit from the JSON change on the new tasks.

## What happened on webhooks?

All four live MirrorArc packages included the passage that links Anthropic’s event `id` to the `webhook-id` header. The previous build returned it in **0/4**. Both builds found all six requested header names in each of four packages. The four new MCP sessions made one native lookup each, down from two each in the previous trial. Web-only sessions made 14 calls in total. All eight current replies passed all checks.

| Web only → Fields | Strict checks | Web calls | Mean uncached tokens | Mean time |
|---|---:|---:|---:|---:|
| Codex | 16/16 → 16/16 | 5 → 2 | 10,707 → 10,946 (+2.2%) | 16.78 s → 14.31 s (−14.7%) |
| Claude Code | 16/16 → 16/16 | 9 → 2 | 79,434 → 20,361 (−74.4%) | 20.85 s → 14.49 s (−30.5%) |

Codex used 18,209 uncached tokens with MirrorArc in the first webhook round and 3,683 in the second. Main input stayed near 68,000 tokens, but cache reads covered 73.8% and 95.1% of input respectively. The two-round mean was 2.2% above web only. [Inspect the two pairs per agent](https://cz1993.github.io/MirrorArc/benchmarks/?task=webhooks) or [compare the builds](https://cz1993.github.io/MirrorArc/benchmarks/?compare=builds&task=webhooks).

**Why the extra check matters.** An endpoint can have its own `id`. A keyword match alone could credit a passage about the wrong object. The [field check](fields-evidence.json) requires a cited span on the pinned Anthropic page to cover all of line 293, the statement relating the event ID to the delivery header. The checker verified the page hash, excerpt hash and source offsets before counting it. An alternate explanation elsewhere would miss this deliberately narrow test. The check never changes the agent’s answer score.

## What did the JSON change contribute?

We ran the same first requests through the Selection and Fields wheels, with the publisher indexes, page bytes, scope, query, timestamps and budgets held fixed. No agents ran during these checks. The [first replay](fields-replay.json) used 80 requests from Selection. A [second replay](fields-recheck.json) used the new requests, including the four previously unseen tickets. Each wheel reproduced its own first packages and agent-facing text byte for byte. The `unchanged` flag compares the complete serialized packages across builds after restoring the original timestamps.

| Request set · Selection → Fields | Reference pages | Terms in reference excerpts | Agent-facing text, bytes | Passages |
|---|---:|---:|---:|---:|
| 80 earlier requests | 148 → 148 of 160 | 522 → 529 of 624 | 227,751 → 229,281 | 402 → 406 |
| 96 current requests | 166 → 166 of 192 | 594 → 598 of 752 | 272,697 → 274,941 | 469 → 475 |
| ↳ 16 on new tasks | 21 → 21 of 32 | 72 → 72 of 128 | 45,266 → 45,266 | 75 → 75 |

On the earlier requests, 74 packages stayed identical. Four webhook packages each gained `id` and two conversation-compaction packages gained three terms between them. Agent-facing text grew 0.7% overall. Each webhook package grew by 196 bytes. Bytes do not measure model tokens.

On current requests, **91/96 packages were byte-identical** across the two wheels. The four webhook requests each gained the missing field. One structured-output request added 1,460 bytes and two passages without another target match. No request lost a target term. The observed gain in this second replay was confined to webhooks.

## Did the new build outperform the previous one?

The [live build comparison](RESULTS.md#selection-mcp--fields-mcp) uses the same 20 tickets, agents and repetitions with MCP enabled. Each client wrote fresh queries. Network latency, model decisions and cache reads varied. The webhook rows are a subset of the totals.

| Selection MCP → Fields MCP | Strict checks | Web calls | Mean uncached tokens | Mean time |
|---|---:|---:|---:|---:|
| All repeated · Codex | 320/320 → 320/320 | 54 → 52 | 6,128 → 7,282 (+18.8%) | 16.89 s → 16.39 s (−3.0%) |
| All repeated · Claude Code | 296/320 → 320/320 | 46 → 39 | 24,333 → 25,114 (+3.2%) | 10.40 s → 10.00 s (−3.8%) |
| Webhook · Codex | 16/16 → 16/16 | 4 → 2 | 4,610 → 10,946 (+137.5%) | 20.12 s → 14.31 s (−28.9%) |
| Webhook · Claude Code | 16/16 → 16/16 | 4 → 2 | 35,178 → 20,361 (−42.1%) | 14.90 s → 14.49 s (−2.8%) |

Across the repeated tasks, both clients finished slightly sooner. Native web calls fell from 100 to 91. **Uncached tokens increased for both clients** relative to Selection. Codex used 18.8% more and Claude Code used 3.2% more. The first live packages matched 145/160 reference pages and 526/624 target terms, compared with 148/160 and 522/624 for Selection. Independent live runs cannot isolate the source of those differences.

### Lessons from the two rounds

| Task set | First round | Second round |
|---|---|---|
| Original | Both clients passed all checks. Together they made seven native calls with MirrorArc. | Six native calls. Both clients again passed all checks. |
| Transfer | All four native calls with MirrorArc concerned batch recovery. | One recovery lookup. Both web-only formatting failures occurred here. |
| Adapters | Codex took 8.0% longer with MirrorArc. Claude Code requested extra packages for images and structured output. | Codex finished 4.9% sooner. Guide coverage fell from 15/16 to 14/16. |
| Integrations | Both webhook packages had the full ID explanation. Codex used 37.2% more uncached tokens across the set. | Both webhook packages still had the explanation. Codex used 33.6% fewer tokens. |
| Operations | The workflow-control packages missed both intended guides for both clients. | The misses repeated. All four workflow packages combined found 0/8 reference pages. |
| Interfaces | The first packages covered 40/64 terms. Codex finished 16.5% sooner. | Coverage fell to 32/64. Codex took 1.2% longer despite using 10.4% fewer uncached tokens. |

**What to try next.** Test whether page selection can distinguish general guides from feature-specific variants for workflow controls, conversation history and document citations. Check whether each extra passage supplies a missing fact. Keep these 24 tickets for regression testing and freeze different tickets for the next transfer test.

## Earlier page-selection experiment

The Tables webhook packages all found the OpenAI guide and missed Anthropic’s organization guide. The Selection ranker uses the task to qualify a short query and recognizes a feature even when the publisher appends a preview label. Try the [webhook example](../DOCS_MCP.md#distinguish-a-guide-from-an-endpoint).

We replayed the [64 first requests from Tables](selection-replay.json) with the original publisher files, queries, scopes and budgets. The earlier installed build reproduced the recorded guide, term, byte and passage counts on every request. Selection improved term coverage on ten requests. None lost matches. No agent ran during replay.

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

The **Fields** wheel used in the 96 MCP-enabled sessions has SHA-256 `ab0cc2f02a8a78bb0f745e829f5d8b319c16338a20119c85f89bf80f051d752d`. The experiment used a separate local installation with the same client versions and package budgets. All 96 controls had MirrorArc disabled. The ranking change is confined to `public_docs/search.py`. The live comparisons include tool retries.

The **Selection** wheel used in the 160 live sessions has SHA-256 `ff94549694a6c01c2167680ba0b451a9d6519f1dff07e4110412f8f41bf74927`. It changed the page ranker. The two-source limit, 4,000-token estimate, passage selection and response format stayed the same as in Tables.

The Tables wheel used for the earlier 128 live sessions has SHA-256 `8696fb75a634815a95f8016383f1aaacc9c187b900a0395c96369c954c0cdb21`. The subsequent fix for dotted header names and oversized rows produced wheel `3667857cbb65cdbe251914834001224b8200feb758ef6b8f34bed643eb56934e`. With the original source bytes, requests and timestamps all 64 serialized packages and agent text responses matched byte for byte. The fix received no separate live scores.

## What we tested

Each synthetic engineering ticket asks four questions about OpenAI and four about Anthropic. The agent returns a single JSON object with its answers and source URLs. Every task has the same scoring weight. Open the [exact prompts, answer keys, reference URLs and content hashes](tasks.json) to inspect the questions.

| Set | Four tickets | How to interpret it |
|---|---|---|
| Original | Parallel tool results, batch sizing, project instructions, prompt caching | All eight builds ran these tasks. They informed earlier retrieval work. |
| Transfer | Streaming events, PDF inputs, API errors, interrupted batch recovery | New for Compact. The Coverage build used these failures during development. |
| Adapters | Image inputs, structured JSON, web-search citations, rate-limit headers | New for Coverage. The rate-limit failure informed Tables. The archived ID remains `heldout`. |
| Integrations | Webhook headers, lifecycle hook events, remote MCP configuration, deferred tool discovery | New for Tables. Webhook misses informed Selection. |
| Operations | Sandbox results, conversation compaction, reusable workflow controls, fast request routing | New for Selection. These are repeated tasks for Fields. |
| Interfaces | Reasoning budgets, document citations, programmatic function calls, conversation history | New for Fields. An independent author froze 32 answer fields and the session order before tuning. All eight reference pages were new to the keys. |

For a new task, the first repetition measures first exposure in this experiment. The second checks consistency. A held-out ticket can still be familiar to a model. There are 24 tasks and 192 answer positions in the latest trial. Repetitions and client comparisons reuse those fields.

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
| Fields | Find short JSON properties in object examples and Markdown. Keep separate evidence for the related HTTP header. |

## What changed in retrieval

The server considers root keys in valid JSON objects and field definitions in prose or tables. A quoted field name preserves case. A header suffix, string value or nested key alone cannot earn a root-property match. For a request about both a field and a header, a passage that mentions the two together can outrank an unrelated object’s field table. See [how to ask for a JSON field](../DOCS_MCP.md#ask-for-a-json-field-and-its-meaning).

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

The first command verifies the paired design, prompt hashes, counter ranges, replay baselines and generated files. The second rebuilds the [summary tables](RESULTS.md), [individual rounds](ROUNDS.md), [overview](overview.svg) and [README chart](summary.svg). Each object in [measurements.json](measurements.json) under `rounds` records one build, set, repetition, checksum of the local round record and its sessions. Each row has a ticket ID, client, condition, order, score, main token counts, uncached helper tokens, elapsed milliseconds, web calls, returned packages and first-package coverage. The `prefix` flag identifies a failed reply whose JSON suffix independently matched all eight expected fields. That check never changes its score.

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
