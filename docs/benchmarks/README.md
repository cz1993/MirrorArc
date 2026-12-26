# Does MirrorArc reduce documentation lookups?

[Summary tables](RESULTS.md) · [Every pair by round](ROUNDS.md) · [Session counters](measurements.json) · [Tickets, keys and sources](tasks.json)

**In 128 fresh sessions, the agents made 63 native web calls with MirrorArc and 234 without it, a 73.1% reduction.** On the 12 previously tested tasks, calls fell from 179 to 29. On four new tasks, they fell from 55 to 34. MirrorArc fetches the documentation itself. The counts measure the agents’ own web tools and exclude the server’s network requests.

The **Tables** build ran on 26 December 2026 UTC. Each client ran each ticket twice in both modes. The [full history](RESULTS.md#every-saved-round) contains 384 sessions across 24 rounds and six builds.

[![Native web calls, uncached tokens, time and strict checks across 64 matched pairs](overview.svg)](RESULTS.md#tables-compared-with-web-only)

## Previously tested and new tasks

Read web only → web plus MirrorArc. Strict checks and native web calls are totals. Uncached tokens include output and separately reported helper work. Time and tokens are means per session.

| Task set · client | Strict checks | Web calls | Uncached tokens | Elapsed time |
|---|---:|---:|---:|---:|
| 12 repeated · Codex | 192/192 → 192/192 | 74 → 13 | 8,785 → 8,322 (−5.3%) | 19.65 → 13.91 s (−29.2%) |
| 12 repeated · Claude Code | 168/192 → 192/192 | 105 → 16 | 61,138 → 16,762 (−72.6%) | 17.16 → 7.73 s (−54.9%) |
| 4 new · Codex | 64/64 → 64/64 | 22 → 16 | 8,946 → 6,786 (−24.1%) | 17.90 → 19.00 s (+6.1%) |
| 4 new · Claude Code | 64/64 → 64/64 | 33 → 18 | 75,615 → 36,459 (−51.8%) | 18.83 → 13.90 s (−26.2%) |

Across all 16 tickets, **Codex used 10.1% fewer uncached tokens and finished 21.0% sooner**. **Claude Code used 66.5% fewer uncached tokens and finished 47.2% sooner**. Claude Code’s main model alone used 35.1% fewer uncached tokens. The 24-check improvement in its strict score came entirely from three formatting failures in web-only sessions. We observed no difference in the underlying answer values.

Both clients passed every check on the new tasks. All 16 enabled sessions on those tickets still used the web. Codex saved tokens in six of eight pairs, but finished sooner in only three. On webhook mapping it made the same six calls as the control and took 31.7% longer. Claude Code saved tokens in seven pairs and time in five. See [consistency and helper usage](RESULTS.md#consistency-and-helper-usage).

### What happened on the new tickets

All four webhook packages found the OpenAI guide. None included the Anthropic organization webhook guide, even though it appeared in the publisher index. The first packages contained **12 of 24** target header names on the expected pages. Supplying the two reference page IDs in a separate, unscored replay raised this to **24 of 24**. That isolates a page selection problem. The agents did not receive the answer keys or page IDs during the trial.

For an agent working on webhooks now, [choose the sources first](../DOCS_MCP.md#choose-the-sources-first) and pass `openai-api/guides/webhooks` and `claude-api/manage-claude/organization-webhooks` as `doc_ids`. Check that they still appear in the current indexes.

On the lifecycle task, the first packages contained **15 of 32** requested event names in complete rows of the primary summary tables. Other sections sometimes contained the event names. The [per-publisher checks](RESULTS.md#evidence-on-new-tasks) show which table evidence was available before any web follow-up.

## What changed for rate-limit headers

The old server found both reference guides on all four requests. It returned **6 of 32 complete definition rows and none of the eight column headings**. With the same inputs and the same budgets, the new server returned all 32 rows and all eight headings. The [live runs](RESULTS.md#rate-limit-header-evidence) repeated that result with fresh queries.

| Agent on rate-limit headers | Strict checks | Native web calls | Mean uncached tokens | Mean seconds |
|---|---:|---:|---:|---:|
| Codex | 16 → 16 | 3 → 2 | 5,796 → 3,840 (−33.8%) | 16.02 → 14.37 (−10.3%) |
| Claude Code | 16 → 16 | 4 → 0 | 30,748 → 8,210 (−73.3%) | 8.28 → 5.75 (−30.5%) |

The previous enabled clients made seven native web calls on headers. This time they made two, both during the second Codex attempt. All agents already answered every field correctly on this ticket. The benefit here was less work to reach the same answer.

## What the averages hide

- **Codex spent more uncached tokens on two tasks despite using no web tools.** Structured response validation used 79% more and citation parsing used 92% more. Total input shrank on both, but the share read from cache fell from 92.7% to 75.2% and from 91.3% to 75.3%, respectively. This outweighed the token savings on headers and images. The Adapters set used 24.1% more uncached tokens overall.
- **Batch sizing and batch recovery behaved differently.** Codex used twice as many uncached tokens on sizing and took 5.6% longer. On recovery it used 24.5% fewer and finished 24.2% sooner. Recovery accounted for all six enabled web calls on the Transfer set, even though every target term was present.
- **Strict scores include formatting.** Two web-only Claude Code PDF responses and one error-routing response started with prose. Each earned zero under the frozen rule. All eight values in each JSON suffix were correct. See [every answer below full credit](RESULTS.md#answers-below-full-credit).
- **Two repetitions are a small sample.** A slow web call, a different search query or a cache hit can move a mean. [Per-pair results](ROUNDS.md) show when the direction changed. The new tickets test transfer to four additional tasks, with no claim of statistical significance.

## Which build was measured?

The Tables wheel used in all 128 live sessions has SHA-256 `8696fb75a634815a95f8016383f1aaacc9c187b900a0395c96369c954c0cdb21`. Independent review identified two edge cases. The follow-up build distinguishes dotted and qualified HTTP field names and considers matching column labels when reporting oversized rows. Its SHA-256 is `3667857cbb65cdbe251914834001224b8200feb758ef6b8f34bed643eb56934e`.

We ran all 64 recorded package requests through the follow-up wheel with the original page bytes, request parameters and timestamps. Every serialized context package and every agent-facing text response matched byte for byte. This was an offline check. All live token, time, web and accuracy figures belong to the measured wheel.

## What we tested

Each synthetic engineering ticket asks four questions about OpenAI and four about Anthropic. The agent returns a single JSON object with its answers and source URLs. Every task has the same scoring weight. Open the [exact prompts, answer keys, reference URLs and content hashes](tasks.json) to inspect the questions.

| Set | Four tickets | How to interpret it |
|---|---|---|
| Original | Parallel tool results, batch sizing, project instructions, prompt caching | All six builds ran these tasks. They informed earlier retrieval work. |
| Transfer | Streaming events, PDF inputs, API errors, interrupted batch recovery | New for Compact. The Coverage build used these failures during development. |
| Adapters | Image inputs, structured JSON, web-search citations, rate-limit headers | New for Coverage. The rate-limit failure informed Tables. The archived ID remains `heldout`. |
| Integrations | Webhook headers, lifecycle hook events, remote MCP configuration, deferred tool discovery | Four new tickets with eight new reference pages. We froze prompts, answer keys and order before changing retrieval. Neither repetition informed the measured build. |

For a new task, the first repetition measures first exposure in this experiment. The second checks consistency. A held-out ticket can still be familiar to a model. There are 16 tasks and 128 distinct answer fields in the latest trial. Repetitions and client comparisons reuse those fields.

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

## What changed in retrieval

A heading and a distant table row can each have their own source range and hash. Consecutive rows stay together while they fit in one passage. The server can report a matching row that is too long to quote intact. For HTTP headers, retrieval ignores case and distinguishes complete names from other fields that share a prefix. The cited text keeps its original spelling. Both builds use the same two-source, 4,000-token estimate in the benchmark. A page can supply up to four passages of at most 640 characters each, with a combined limit of 1,920 characters per page.

### Separate retrieval from agent behavior

The [Tables replay](table-replay.json) used the first package request from each of 48 enabled Coverage sessions. We verified the publisher indexes and selected pages against the saved SHA-256 hashes and reused the same tasks, queries and budgets. No model ran. This measures retrieval for a fixed request. Live sessions let the agent write new requests.

| Replayed set | Expected guide URLs | Target terms | Agent text, bytes |
|---|---:|---:|---:|
| Original | 32 → 32 of 32 | 112 → 112 of 112 | 43,515 → 43,515 |
| Transfer | 29 → 29 of 32 | 110 → 110 of 128 | 46,068 → 44,909 |
| Adapters | 24 → 24 of 32 | 65 → 91 of 128 | 43,209 → 45,804 |

All 26 additional matches came from rate-limit headers. The four header requests grew from 8,876 to 11,864 bytes of text across both agents, a 33.7% increase. The [earlier Compact to Coverage replay](replay.json) and [both comparison tables](RESULTS.md#replay-of-fixed-requests) remain available.

### Check the actual rows

The [rate-limit check](header-rows.json) requires one cited range to cover the whole original row that defines each target field on the correct reference page. A column heading counts only when its names and alignment rule appear together. The checker used original page hashes and character offsets, independently of the selector. It applied the same rule to saved Coverage packages, the replay and fresh Tables packages.

Two [additional diagnostics](integration-evidence.json) examine the new tickets. For webhooks, count the three requested header names in the excerpts for each reference page. For lifecycle hooks, count an event only when an excerpt contains its full row from the first lifecycle summary table. The pinned OpenAI rows are on lines 26, 27 and 29, with two events on line 26. The Anthropic rows are on lines 46, 50, 51 and 59. An alternate table can still provide useful evidence. These checks leave the answer scores unchanged.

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
