# Documentation MCP results

[Method and findings](README.md) · [Every paired run](ROUNDS.md) · [Measured sessions](measurements.json) · [Prompts and answer keys](tasks.json)

384 sessions across 24 rounds and 6 builds. Each pair runs one ticket with the same agent in both modes.

Read each row from web only to web plus MirrorArc, except in the build comparison. Checks and native web calls are totals. Each session has eight checks. Tokens and seconds are means per session. Percentages use unrounded totals. Negative means less.

## Tables compared with web only

| Task set and agent | Pairs | Correct | Uncached tokens | Seconds | Web calls |
|---|---:|---:|---:|---:|---:|
| Original · Codex | 8 | 64 → 64 | 8,891 → 9,140 (+2.8%) | 20.48 → 15.31 (-25.3%) | 27 → 6 |
| Original · Claude Code | 8 | 64 → 64 | 67,271 → 19,008 (-71.7%) | 17.44 → 7.69 (-55.9%) | 34 → 3 |
| Transfer · Codex | 8 | 64 → 64 | 10,224 → 6,839 (-33.1%) | 19.87 → 12.65 (-36.4%) | 26 → 2 |
| Transfer · Claude Code | 8 | 40 → 64 | 73,608 → 12,237 (-83.4%) | 23.80 → 6.63 (-72.1%) | 51 → 4 |
| Adapters · Codex | 8 | 64 → 64 | 7,241 → 8,986 (+24.1%) | 18.59 → 13.78 (-25.9%) | 21 → 5 |
| Adapters · Claude Code | 8 | 64 → 64 | 42,534 → 19,042 (-55.2%) | 10.24 → 8.88 (-13.3%) | 20 → 9 |
| Integrations · Codex | 8 | 64 → 64 | 8,946 → 6,786 (-24.1%) | 17.90 → 19.00 (+6.1%) | 22 → 16 |
| Integrations · Claude Code | 8 | 64 → 64 | 75,615 → 36,459 (-51.8%) | 18.83 → 13.90 (-26.2%) | 33 → 18 |
| All repeated tasks · Codex | 24 | 192 → 192 | 8,785 → 8,322 (-5.3%) | 19.65 → 13.91 (-29.2%) | 74 → 13 |
| All repeated tasks · Claude Code | 24 | 168 → 192 | 61,138 → 16,762 (-72.6%) | 17.16 → 7.73 (-54.9%) | 105 → 16 |
| All tested sets · Codex | 32 | 256 → 256 | 8,826 → 7,938 (-10.1%) | 19.21 → 15.18 (-21.0%) | 96 → 29 |
| All tested sets · Claude Code | 32 | 232 → 256 | 64,757 → 21,686 (-66.5%) | 17.58 → 9.27 (-47.2%) | 138 → 34 |

## Consistency and helper usage

Each win compares one ticket and repetition. Ties are excluded from the win count. Main and helper figures are uncached tokens per session. Codex reports one total.

| Set and agent | Token wins | Time wins | Main model | Helpers |
|---|---:|---:|---:|---:|
| Original · Codex | 4/8 | 7/8 | 8,891 → 9,140 (+2.8%) | — |
| Original · Claude Code | 8/8 | 8/8 | 18,268 → 8,520 (-53.4%) | 49,004 → 10,489 |
| Transfer · Codex | 6/8 | 8/8 | 10,224 → 6,839 (-33.1%) | — |
| Transfer · Claude Code | 8/8 | 8/8 | 22,006 → 12,237 (-44.4%) | 51,602 → 0 |
| Adapters · Codex | 3/8 | 6/8 | 7,241 → 8,986 (+24.1%) | — |
| Adapters · Claude Code | 6/8 | 6/8 | 17,276 → 14,658 (-15.2%) | 25,258 → 4,384 |
| Integrations · Codex | 6/8 | 3/8 | 8,946 → 6,786 (-24.1%) | — |
| Integrations · Claude Code | 7/8 | 5/8 | 21,289 → 15,765 (-25.9%) | 54,326 → 20,694 |

## Cache reads by round

A smaller input can still leave more uncached tokens if the client records fewer cache reads. The share is total cache reads divided by total main input within each mode. These figures exclude output and helpers.

| Set · round · agent | Mean input | Cache read share | Mean uncached input |
|---|---:|---:|---:|
| Original · 1 · Codex | 99,810 → 78,512 (-21.3%) | 91.4% → 87.8% | 8,564 → 9,554 (+11.6%) |
| Original · 1 · Claude Code | 44,376 → 22,621 (-49.0%) | 57.2% → 64.3% | 18,982 → 8,070 (-57.5%) |
| Original · 2 · Codex | 99,808 → 55,831 (-44.1%) | 91.7% → 85.5% | 8,323 → 8,106 (-2.6%) |
| Original · 2 · Claude Code | 41,034 → 22,410 (-45.4%) | 61.2% → 65.0% | 15,937 → 7,848 (-50.8%) |
| Transfer · 1 · Codex | 80,533 → 55,314 (-31.3%) | 87.3% → 87.1% | 10,236 → 7,123 (-30.4%) |
| Transfer · 1 · Claude Code | 65,746 → 29,153 (-55.7%) | 68.6% → 60.0% | 20,640 → 11,675 (-43.4%) |
| Transfer · 2 · Codex | 99,498 → 57,853 (-41.9%) | 90.5% → 89.5% | 9,415 → 6,054 (-35.7%) |
| Transfer · 2 · Claude Code | 67,908 → 29,185 (-57.0%) | 69.0% → 60.0% | 21,034 → 11,680 (-44.5%) |
| Adapters · 1 · Codex | 75,616 → 59,350 (-21.5%) | 89.1% → 86.6% | 8,223 → 7,963 (-3.2%) |
| Adapters · 1 · Claude Code | 32,382 → 39,447 (+21.8%) | 47.0% → 58.5% | 17,164 → 16,364 (-4.7%) |
| Adapters · 2 · Codex | 84,231 → 64,399 (-23.5%) | 93.5% → 85.4% | 5,484 → 9,394 (+71.3%) |
| Adapters · 2 · Claude Code | 28,676 → 31,619 (+10.3%) | 42.9% → 63.0% | 16,368 → 11,705 (-28.5%) |
| Integrations · 1 · Codex | 84,409 → 89,942 (+6.6%) | 91.1% → 93.3% | 7,538 → 6,041 (-19.9%) |
| Integrations · 1 · Claude Code | 43,775 → 47,694 (+9.0%) | 54.0% → 72.3% | 20,146 → 13,230 (-34.3%) |
| Integrations · 2 · Codex | 79,372 → 89,185 (+12.4%) | 87.8% → 92.4% | 9,645 → 6,750 (-30.0%) |
| Integrations · 2 · Claude Code | 57,474 → 47,851 (-16.7%) | 63.8% → 65.2% | 20,801 → 16,641 (-20.0%) |

## First package and web use

Only MCP sessions count here. A guide match requires the reference URL. The first term count checks excerpts from that guide. The second allows any selected page from the correct publisher. Both are lexical checks. Web use counts sessions with a native web call.

| Build · set | Both guides | Reference pages | Guide terms | Publisher terms | Used web | Web calls | Packages |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original · Original | 12/16 | 26/32 | 56/112 | 58/112 | 12/16 | 32 | 17 |
| Retrieval · Original | 13/16 | 29/32 | 95/112 | 95/112 | 6/16 | 8 | 17 |
| Refined · Original | 16/16 | 32/32 | 111/112 | 111/112 | 6/16 | 6 | 16 |
| Compact · Original | 16/16 | 32/32 | 109/112 | 109/112 | 9/16 | 16 | 16 |
| Compact · Transfer | 1/16 | 16/32 | 44/128 | 48/128 | 16/16 | 59 | 18 |
| Coverage · Original | 16/16 | 32/32 | 112/112 | 112/112 | 6/16 | 12 | 16 |
| Coverage · Transfer | 14/16 | 29/32 | 110/128 | 113/128 | 10/16 | 21 | 17 |
| Coverage · Adapters | 11/16 | 24/32 | 65/128 | 79/128 | 14/16 | 25 | 16 |
| Tables · Original | 16/16 | 32/32 | 106/112 | 106/112 | 6/16 | 9 | 16 |
| Tables · Transfer | 16/16 | 32/32 | 128/128 | 128/128 | 4/16 | 6 | 16 |
| Tables · Adapters | 11/16 | 25/32 | 98/128 | 108/128 | 7/16 | 14 | 16 |
| Tables · Integrations | 9/16 | 25/32 | 89/128 | 89/128 | 16/16 | 34 | 16 |

## Rate-limit header evidence

Each [first package](header-rows.json) can contribute eight complete definition rows and two column headings. A row counts when a cited span covers its entire original line. A heading includes the column names and alignment rule. The replay used the earlier agents’ exact requests. Live sessions allowed new wording.

| Run | Packages | Complete rows | Column headings |
|---|---:|---:|---:|
| Coverage live | 4 | 6/32 | 0/8 |
| Tables replay | 4 | 32/32 | 8/8 |
| Tables live | 4 | 32/32 | 8/8 |

## Evidence on new tasks

These [supplementary checks](integration-evidence.json) use the first Tables package in each enabled session. They count three webhook header names per reference page and four event names per page in fully cited rows of the first lifecycle table. Two events can share a row. The final answer is scored separately.

| Check · agent | OpenAI | Anthropic | Combined |
|---|---:|---:|---:|
| Webhook header names · Codex | 6/6 | 0/6 | 6/12 |
| Webhook header names · Claude Code | 6/6 | 0/6 | 6/12 |
| Events in complete rows · Codex | 0/8 | 6/8 | 6/16 |
| Events in complete rows · Claude Code | 3/8 | 6/8 | 9/16 |

## Replay of fixed requests

The newer server repeated the earlier first requests with the same publisher index and budgets. Neither agent ran during replay. Text bytes measure the agent view. The header row is part of Adapters and does not add extra requests.

### Coverage → Tables

[48 saved requests](table-replay.json)

| Set | Guides | Terms | Text bytes | Passages |
|---|---:|---:|---:|---:|
| Original | 32 → 32 | 112 → 112 | 43,515 → 43,515 | 80 → 80 |
| Transfer | 29 → 29 | 110 → 110 | 46,068 → 44,909 | 85 → 85 |
| Adapters | 24 → 24 | 65 → 91 | 43,209 → 45,804 | 67 → 80 |
| ↳ Rate-limit headers only | 8 → 8 | 6 → 32 | 8,876 → 11,864 | 10 → 24 |

### Compact → Coverage

[32 saved requests](replay.json)

| Set | Guides | Terms | Text bytes | Passages |
|---|---:|---:|---:|---:|
| Original | 32 → 32 | 109 → 112 | 43,980 → 43,871 | 73 → 77 |
| Transfer | 16 → 32 | 44 → 128 | 31,837 → 51,169 | 44 → 97 |

## Coverage MCP → Tables MCP

These are separate live trials on common tickets. Search results, model responses, cache hits and network latency can change between builds.

| Task set and agent | Pairs | Correct | Uncached tokens | Seconds | Web calls |
|---|---:|---:|---:|---:|---:|
| Original · Codex | 8 | 64 → 64 | 8,364 → 9,140 (+9.3%) | 15.60 → 15.31 (-1.9%) | 9 → 6 |
| Original · Claude Code | 8 | 64 → 64 | 19,196 → 19,008 (-1.0%) | 8.20 → 7.69 (-6.3%) | 3 → 3 |
| Transfer · Codex | 8 | 64 → 64 | 10,480 → 6,839 (-34.7%) | 15.85 → 12.65 (-20.2%) | 7 → 2 |
| Transfer · Claude Code | 8 | 56 → 64 | 22,418 → 12,237 (-45.4%) | 11.13 → 6.63 (-40.4%) | 14 → 4 |
| Adapters · Codex | 8 | 64 → 64 | 4,771 → 8,986 (+88.3%) | 16.16 → 13.78 (-14.8%) | 9 → 5 |
| Adapters · Claude Code | 8 | 64 → 64 | 37,461 → 19,042 (-49.2%) | 13.20 → 8.88 (-32.8%) | 16 → 9 |

## Tables by task

| Task and agent | Pairs | Correct | Uncached tokens | Seconds | Web calls |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 2 | 16 → 16 | 11,578 → 5,506 (-52.4%) | 20.91 → 12.01 (-42.5%) | 8 → 0 |
| Out-of-order tool calls · Claude Code | 2 | 16 → 16 | 45,272 → 7,964 (-82.4%) | 9.05 → 5.19 (-42.7%) | 4 → 0 |
| Nightly batch sizing · Codex | 2 | 16 → 16 | 6,716 → 13,590 (+102.3%) | 14.94 → 15.78 (+5.6%) | 4 → 2 |
| Nightly batch sizing · Claude Code | 2 | 16 → 16 | 53,164 → 8,134 (-84.7%) | 16.90 → 5.36 (-68.3%) | 8 → 0 |
| Repository instructions · Codex | 2 | 16 → 16 | 7,944 → 5,966 (-24.9%) | 20.53 → 14.12 (-31.2%) | 6 → 1 |
| Repository instructions · Claude Code | 2 | 16 → 16 | 73,732 → 8,319 (-88.7%) | 23.22 → 6.52 (-71.9%) | 15 → 0 |
| Prompt cache telemetry · Codex | 2 | 16 → 16 | 9,326 → 11,500 (+23.3%) | 25.54 → 19.32 (-24.4%) | 9 → 3 |
| Prompt cache telemetry · Claude Code | 2 | 16 → 16 | 96,918 → 51,616 (-46.7%) | 20.58 → 13.70 (-33.4%) | 7 → 3 |
| Streaming event handling · Codex | 2 | 16 → 16 | 7,648 → 3,476 (-54.5%) | 19.48 → 10.80 (-44.6%) | 6 → 0 |
| Streaming event handling · Claude Code | 2 | 16 → 16 | 103,364 → 8,063 (-92.2%) | 26.79 → 5.42 (-79.8%) | 12 → 0 |
| PDF input adapters · Codex | 2 | 16 → 16 | 7,121 → 12,663 (+77.8%) | 17.38 → 12.23 (-29.6%) | 5 → 0 |
| PDF input adapters · Claude Code | 2 | 0 → 16 | 64,773 → 8,398 (-87.0%) | 23.56 → 5.25 (-77.7%) | 14 → 0 |
| API error routing · Codex | 2 | 16 → 16 | 16,699 → 4,102 (-75.4%) | 22.44 → 12.24 (-45.4%) | 7 → 0 |
| API error routing · Claude Code | 2 | 8 → 16 | 50,964 → 8,448 (-83.4%) | 20.23 → 5.86 (-71.0%) | 12 → 0 |
| Interrupted batch recovery · Codex | 2 | 16 → 16 | 9,426 → 7,114 (-24.5%) | 20.19 → 15.31 (-24.2%) | 8 → 2 |
| Interrupted batch recovery · Claude Code | 2 | 16 → 16 | 75,329 → 24,038 (-68.1%) | 24.63 → 10.00 (-59.4%) | 13 → 4 |
| Vision request adapters · Codex | 2 | 16 → 16 | 9,336 → 6,480 (-30.6%) | 19.74 → 16.99 (-13.9%) | 7 → 3 |
| Vision request adapters · Claude Code | 2 | 16 → 16 | 27,091 → 37,861 (+39.8%) | 11.70 → 16.47 (+40.7%) | 6 → 7 |
| Structured response validation · Codex | 2 | 16 → 16 | 7,155 → 12,804 (+78.9%) | 19.18 → 11.04 (-42.4%) | 6 → 0 |
| Structured response validation · Claude Code | 2 | 16 → 16 | 55,850 → 8,115 (-85.5%) | 9.52 → 5.32 (-44.1%) | 4 → 0 |
| Web search citation parser · Codex | 2 | 16 → 16 | 6,678 → 12,820 (+92.0%) | 19.42 → 12.71 (-34.5%) | 5 → 0 |
| Web search citation parser · Claude Code | 2 | 16 → 16 | 56,447 → 21,982 (-61.1%) | 11.46 → 7.98 (-30.4%) | 6 → 2 |
| Rate limit response headers · Codex | 2 | 16 → 16 | 5,796 → 3,840 (-33.8%) | 16.02 → 14.37 (-10.3%) | 3 → 2 |
| Rate limit response headers · Claude Code | 2 | 16 → 16 | 30,748 → 8,210 (-73.3%) | 8.28 → 5.75 (-30.5%) | 4 → 0 |
| Webhook receiver mapping · Codex | 2 | 16 → 16 | 10,802 → 7,956 (-26.3%) | 17.40 → 22.92 (+31.7%) | 6 → 6 |
| Webhook receiver mapping · Claude Code | 2 | 16 → 16 | 85,063 → 57,176 (-32.8%) | 24.65 → 19.24 (-21.9%) | 10 → 7 |
| Lifecycle event routing · Codex | 2 | 16 → 16 | 8,156 → 8,226 (+0.9%) | 19.11 → 18.75 (-1.9%) | 6 → 4 |
| Lifecycle event routing · Claude Code | 2 | 16 → 16 | 109,444 → 45,460 (-58.5%) | 20.08 → 13.03 (-35.1%) | 7 → 2 |
| Remote MCP configuration · Codex | 2 | 16 → 16 | 9,552 → 4,348 (-54.5%) | 20.15 → 16.51 (-18.1%) | 6 → 3 |
| Remote MCP configuration · Claude Code | 2 | 16 → 16 | 71,478 → 12,246 (-82.9%) | 21.14 → 10.85 (-48.7%) | 12 → 6 |
| Deferred tool discovery · Codex | 2 | 16 → 16 | 7,276 → 6,614 (-9.1%) | 14.94 → 17.82 (+19.3%) | 4 → 3 |
| Deferred tool discovery · Claude Code | 2 | 16 → 16 | 36,476 → 30,953 (-15.1%) | 9.47 → 12.48 (+31.8%) | 4 → 3 |

## Every saved round

| Build · set · round · agent | Pairs | Correct | Uncached tokens | Seconds | Web calls |
|---|---:|---:|---:|---:|---:|
| Original · Original · 1 · Codex | 4 | 32 → 32 | 9,785 → 9,904 (+1.2%) | 21.51 → 19.58 (-9.0%) | 12 → 6 |
| Original · Original · 1 · Claude Code | 4 | 32 → 32 | 88,967 → 40,501 (-54.5%) | 28.58 → 11.47 (-59.9%) | 20 → 8 |
| Original · Original · 2 · Codex | 4 | 32 → 32 | 8,061 → 9,509 (+18.0%) | 23.01 → 20.63 (-10.3%) | 13 → 8 |
| Original · Original · 2 · Claude Code | 4 | 32 → 32 | 66,425 → 43,079 (-35.1%) | 15.59 → 22.42 (+43.8%) | 15 → 10 |
| Retrieval · Original · 1 · Codex | 4 | 32 → 32 | 11,734 → 9,148 (-22.0%) | 22.41 → 16.04 (-28.4%) | 14 → 3 |
| Retrieval · Original · 1 · Claude Code | 4 | 32 → 32 | 84,422 → 16,336 (-80.6%) | 20.10 → 7.63 (-62.1%) | 19 → 1 |
| Retrieval · Original · 2 · Codex | 4 | 32 → 32 | 9,103 → 10,701 (+17.6%) | 21.95 → 13.78 (-37.2%) | 11 → 2 |
| Retrieval · Original · 2 · Claude Code | 4 | 24 → 32 | 76,950 → 26,173 (-66.0%) | 18.02 → 8.11 (-55.0%) | 19 → 2 |
| Refined · Original · 1 · Codex | 4 | 32 → 32 | 11,460 → 7,212 (-37.1%) | 22.11 → 14.15 (-36.0%) | 13 → 2 |
| Refined · Original · 1 · Claude Code | 4 | 32 → 32 | 73,379 → 15,868 (-78.4%) | 18.29 → 9.22 (-49.6%) | 17 → 1 |
| Refined · Original · 2 · Codex | 4 | 32 → 32 | 9,340 → 7,966 (-14.7%) | 21.34 → 14.84 (-30.5%) | 12 → 2 |
| Refined · Original · 2 · Claude Code | 4 | 32 → 32 | 73,822 → 16,074 (-78.2%) | 20.17 → 8.53 (-57.7%) | 17 → 1 |
| Compact · Original · 1 · Codex | 4 | 32 → 32 | 8,095 → 5,929 (-26.8%) | 23.16 → 17.74 (-23.4%) | 17 → 5 |
| Compact · Original · 1 · Claude Code | 4 | 32 → 32 | 66,923 → 30,518 (-54.4%) | 17.13 → 11.17 (-34.8%) | 17 → 4 |
| Compact · Original · 2 · Codex | 4 | 32 → 32 | 9,426 → 9,602 (+1.9%) | 23.02 → 16.45 (-28.5%) | 14 → 4 |
| Compact · Original · 2 · Claude Code | 4 | 32 → 32 | 70,320 → 20,592 (-70.7%) | 21.64 → 12.11 (-44.0%) | 16 → 3 |
| Compact · Transfer · 1 · Codex | 4 | 32 → 32 | 12,145 → 11,525 (-5.1%) | 24.93 → 22.08 (-11.5%) | 12 → 11 |
| Compact · Transfer · 1 · Claude Code | 4 | 32 → 32 | 79,690 → 35,673 (-55.2%) | 25.90 → 16.31 (-37.0%) | 26 → 15 |
| Compact · Transfer · 2 · Codex | 4 | 32 → 32 | 9,879 → 10,908 (+10.4%) | 22.13 → 24.88 (+12.4%) | 12 → 12 |
| Compact · Transfer · 2 · Claude Code | 4 | 32 → 16 | 68,471 → 45,565 (-33.5%) | 20.86 → 18.51 (-11.3%) | 20 → 21 |
| Coverage · Original · 1 · Codex | 4 | 32 → 32 | 9,967 → 6,192 (-37.9%) | 20.48 → 15.82 (-22.8%) | 13 → 4 |
| Coverage · Original · 1 · Claude Code | 4 | 32 → 32 | 76,584 → 14,415 (-81.2%) | 20.11 → 8.54 (-57.5%) | 17 → 1 |
| Coverage · Original · 2 · Codex | 4 | 32 → 32 | 8,796 → 10,536 (+19.8%) | 21.72 → 15.37 (-29.2%) | 13 → 5 |
| Coverage · Original · 2 · Claude Code | 4 | 32 → 32 | 77,569 → 23,977 (-69.1%) | 26.97 → 7.87 (-70.8%) | 18 → 2 |
| Coverage · Transfer · 1 · Codex | 4 | 32 → 32 | 8,340 → 15,044 (+80.4%) | 22.40 → 15.34 (-31.5%) | 13 → 3 |
| Coverage · Transfer · 1 · Claude Code | 4 | 24 → 32 | 67,956 → 19,172 (-71.8%) | 22.88 → 9.98 (-56.4%) | 27 → 5 |
| Coverage · Transfer · 2 · Codex | 4 | 32 → 32 | 13,326 → 5,916 (-55.6%) | 20.60 → 16.35 (-20.6%) | 14 → 4 |
| Coverage · Transfer · 2 · Claude Code | 4 | 24 → 24 | 73,476 → 25,663 (-65.1%) | 25.05 → 12.29 (-51.0%) | 27 → 9 |
| Coverage · Adapters · 1 · Codex | 4 | 32 → 32 | 10,116 → 5,288 (-47.7%) | 16.36 → 16.26 (-0.6%) | 9 → 4 |
| Coverage · Adapters · 1 · Claude Code | 4 | 32 → 32 | 49,054 → 37,156 (-24.3%) | 11.23 → 13.24 (+18.0%) | 10 → 8 |
| Coverage · Adapters · 2 · Codex | 4 | 32 → 32 | 10,642 → 4,254 (-60.0%) | 19.09 → 16.06 (-15.9%) | 11 → 5 |
| Coverage · Adapters · 2 · Claude Code | 4 | 32 → 32 | 57,180 → 37,766 (-34.0%) | 13.36 → 13.16 (-1.5%) | 12 → 8 |
| Tables · Original · 1 · Codex | 4 | 32 → 32 | 9,024 → 9,913 (+9.8%) | 21.38 → 16.94 (-20.7%) | 14 → 5 |
| Tables · Original · 1 · Claude Code | 4 | 32 → 32 | 70,434 → 23,930 (-66.0%) | 16.05 → 7.85 (-51.1%) | 18 → 2 |
| Tables · Original · 2 · Codex | 4 | 32 → 32 | 8,757 → 8,368 (-4.4%) | 19.58 → 13.67 (-30.2%) | 13 → 1 |
| Tables · Original · 2 · Claude Code | 4 | 32 → 32 | 64,108 → 14,087 (-78.0%) | 18.83 → 7.53 (-60.0%) | 16 → 1 |
| Tables · Transfer · 1 · Codex | 4 | 32 → 32 | 10,612 → 7,359 (-30.7%) | 19.63 → 12.73 (-35.2%) | 12 → 1 |
| Tables · Transfer · 1 · Claude Code | 4 | 24 → 32 | 73,258 → 12,231 (-83.3%) | 24.61 → 6.58 (-73.3%) | 25 → 2 |
| Tables · Transfer · 2 · Codex | 4 | 32 → 32 | 9,834 → 6,318 (-35.8%) | 20.11 → 12.56 (-37.5%) | 14 → 1 |
| Tables · Transfer · 2 · Claude Code | 4 | 16 → 32 | 73,957 → 12,243 (-83.4%) | 22.99 → 6.68 (-71.0%) | 26 → 2 |
| Tables · Adapters · 1 · Codex | 4 | 32 → 32 | 8,579 → 8,285 (-3.4%) | 17.32 → 13.67 (-21.1%) | 10 → 2 |
| Tables · Adapters · 1 · Claude Code | 4 | 32 → 32 | 46,587 → 21,447 (-54.0%) | 10.51 → 9.19 (-12.6%) | 11 → 5 |
| Tables · Adapters · 2 · Codex | 4 | 32 → 32 | 5,903 → 9,687 (+64.1%) | 19.86 → 13.88 (-30.1%) | 11 → 3 |
| Tables · Adapters · 2 · Claude Code | 4 | 32 → 32 | 38,481 → 16,638 (-56.8%) | 9.97 → 8.57 (-14.0%) | 9 → 4 |
| Tables · Integrations · 1 · Codex | 4 | 32 → 32 | 7,911 → 6,427 (-18.8%) | 18.88 → 18.21 (-3.5%) | 12 → 8 |
| Tables · Integrations · 1 · Claude Code | 4 | 32 → 32 | 67,960 → 34,663 (-49.0%) | 15.88 → 14.88 (-6.3%) | 15 → 9 |
| Tables · Integrations · 2 · Codex | 4 | 32 → 32 | 9,982 → 7,146 (-28.4%) | 16.93 → 19.80 (+16.9%) | 10 → 8 |
| Tables · Integrations · 2 · Claude Code | 4 | 32 → 32 | 83,270 → 38,254 (-54.1%) | 21.79 → 12.92 (-40.7%) | 18 → 9 |

## Answers below full credit

The strict score stands even when the complete JSON after an introductory sentence contains eight correct values.

- Retrieval · Original · round 2 · Claude Code · web · instructions scored 0/8. The JSON after a preface matched all eight fields.
- Compact · Transfer · round 2 · Claude Code · mcp · files scored 0/8. The JSON after a preface matched all eight fields.
- Compact · Transfer · round 2 · Claude Code · mcp · cancel scored 0/8. The JSON after a preface matched all eight fields.
- Coverage · Transfer · round 1 · Claude Code · web · files scored 0/8. The JSON after a preface matched all eight fields.
- Coverage · Transfer · round 2 · Claude Code · mcp · files scored 0/8. The JSON after a preface matched all eight fields.
- Coverage · Transfer · round 2 · Claude Code · web · files scored 0/8. The JSON after a preface matched all eight fields.
- Tables · Transfer · round 1 · Claude Code · web · files scored 0/8. The JSON after a preface matched all eight fields.
- Tables · Transfer · round 2 · Claude Code · web · files scored 0/8. The JSON after a preface matched all eight fields.
- Tables · Transfer · round 2 · Claude Code · web · errors scored 0/8. The JSON after a preface matched all eight fields.
