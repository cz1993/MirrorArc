# Documentation MCP results

[Method and findings](README.md) · [Every paired run](ROUNDS.md) · [Measured sessions](measurements.json) · [Prompts and answer keys](tasks.json)

544 sessions across 34 rounds and 7 builds. Each pair runs one ticket with the same agent in both modes.

Read each row from web only to web plus MirrorArc, except in the build comparison. Checks and native web calls are totals. Each session has eight checks. Tokens and seconds are means per session. Percentages use unrounded totals. Negative means less.

## Selection compared with web only

| Task set and agent | Pairs | Correct | Uncached tokens | Seconds | Web calls |
|---|---:|---:|---:|---:|---:|
| Original · Codex | 8 | 64 → 64 | 7,643 → 4,800 (-37.2%) | 22.57 → 15.45 (-31.6%) | 30 → 7 |
| Original · Claude Code | 8 | 64 → 64 | 63,010 → 19,331 (-69.3%) | 16.66 → 8.56 (-48.7%) | 29 → 3 |
| Transfer · Codex | 8 | 64 → 64 | 6,858 → 5,508 (-19.7%) | 21.84 → 15.37 (-29.6%) | 30 → 9 |
| Transfer · Claude Code | 8 | 56 → 64 | 65,134 → 12,844 (-80.3%) | 20.97 → 7.13 (-66.0%) | 44 → 5 |
| Adapters · Codex | 8 | 64 → 64 | 8,127 → 5,539 (-31.9%) | 17.63 → 15.77 (-10.6%) | 20 → 8 |
| Adapters · Claude Code | 8 | 64 → 48 | 55,022 → 26,110 (-52.5%) | 13.28 → 9.49 (-28.5%) | 26 → 11 |
| Integrations · Codex | 8 | 64 → 64 | 7,509 → 5,757 (-23.3%) | 16.77 → 18.08 (+7.8%) | 19 → 13 |
| Integrations · Claude Code | 8 | 64 → 56 | 75,394 → 23,892 (-68.3%) | 18.17 → 13.14 (-27.7%) | 36 → 14 |
| Operations · Codex | 8 | 64 → 64 | 7,490 → 9,035 (+20.6%) | 22.61 → 19.79 (-12.5%) | 31 → 17 |
| Operations · Claude Code | 8 | 56 → 64 | 74,627 → 39,490 (-47.1%) | 19.26 → 13.66 (-29.1%) | 35 → 13 |
| All repeated tasks · Codex | 32 | 256 → 256 | 7,535 → 5,401 (-28.3%) | 19.70 → 16.17 (-18.0%) | 99 → 37 |
| All repeated tasks · Claude Code | 32 | 248 → 232 | 64,640 → 20,544 (-68.2%) | 17.27 → 9.58 (-44.5%) | 135 → 33 |
| All tested sets · Codex | 40 | 320 → 320 | 7,526 → 6,128 (-18.6%) | 20.28 → 16.89 (-16.7%) | 130 → 54 |
| All tested sets · Claude Code | 40 | 304 → 296 | 66,637 → 24,333 (-63.5%) | 17.67 → 10.40 (-41.2%) | 170 → 46 |

## Consistency and helper usage

Each win compares one ticket and repetition. Ties are excluded from the win count. Main and helper figures are uncached tokens per session. Codex reports one total.

| Set and agent | Token wins | Time wins | Main model | Helpers |
|---|---:|---:|---:|---:|
| Original · Codex | 7/8 | 7/8 | 7,643 → 4,800 (-37.2%) | — |
| Original · Claude Code | 8/8 | 7/8 | 14,949 → 8,534 (-42.9%) | 48,061 → 10,796 |
| Transfer · Codex | 6/8 | 7/8 | 6,858 → 5,508 (-19.7%) | — |
| Transfer · Claude Code | 8/8 | 8/8 | 18,984 → 12,844 (-32.3%) | 46,150 → 0 |
| Adapters · Codex | 7/8 | 6/8 | 8,127 → 5,539 (-31.9%) | — |
| Adapters · Claude Code | 6/8 | 6/8 | 18,549 → 16,950 (-8.6%) | 36,474 → 9,161 |
| Integrations · Codex | 6/8 | 1/8 | 7,509 → 5,757 (-23.3%) | — |
| Integrations · Claude Code | 7/8 | 7/8 | 18,600 → 17,105 (-8.0%) | 56,794 → 6,787 |
| Operations · Codex | 3/8 | 7/8 | 7,490 → 9,035 (+20.6%) | — |
| Operations · Claude Code | 7/8 | 7/8 | 18,498 → 12,870 (-30.4%) | 56,129 → 26,620 |

## Cache reads by round

A smaller input can still leave more uncached tokens if the client records fewer cache reads. The share is total cache reads divided by total main input within each mode. These figures exclude output and helpers.

| Set · round · agent | Mean input | Cache read share | Mean uncached input |
|---|---:|---:|---:|
| Original · 1 · Codex | 101,502 → 69,015 (-32.0%) | 92.3% → 94.6% | 7,833 → 3,747 (-52.2%) |
| Original · 1 · Claude Code | 40,277 → 22,543 (-44.0%) | 55.1% → 64.9% | 18,098 → 7,916 (-56.3%) |
| Original · 2 · Codex | 107,283 → 62,578 (-41.7%) | 94.0% → 91.6% | 6,452 → 5,266 (-18.4%) |
| Original · 2 · Claude Code | 33,955 → 22,677 (-33.2%) | 69.5% → 64.4% | 10,365 → 8,076 (-22.1%) |
| Transfer · 1 · Codex | 101,054 → 68,944 (-31.8%) | 94.0% → 91.7% | 6,086 → 5,749 (-5.5%) |
| Transfer · 1 · Claude Code | 53,157 → 33,442 (-37.1%) | 70.1% → 62.5% | 15,888 → 12,556 (-21.0%) |
| Transfer · 2 · Codex | 97,905 → 63,712 (-34.9%) | 93.1% → 92.7% | 6,715 → 4,657 (-30.7%) |
| Transfer · 2 · Claude Code | 63,261 → 32,685 (-48.3%) | 68.4% → 63.5% | 19,998 → 11,918 (-40.4%) |
| Adapters · 1 · Codex | 75,516 → 68,667 (-9.1%) | 90.1% → 94.3% | 7,472 → 3,883 (-48.0%) |
| Adapters · 1 · Claude Code | 35,870 → 45,560 (+27.0%) | 50.2% → 63.8% | 17,868 → 16,506 (-7.6%) |
| Adapters · 2 · Codex | 79,110 → 70,870 (-10.4%) | 89.8% → 90.8% | 8,065 → 6,504 (-19.4%) |
| Adapters · 2 · Claude Code | 36,162 → 42,747 (+18.2%) | 50.1% → 62.7% | 18,036 → 15,936 (-11.6%) |
| Integrations · 1 · Codex | 79,348 → 78,612 (-0.9%) | 89.1% → 94.1% | 8,688 → 4,633 (-46.7%) |
| Integrations · 1 · Claude Code | 41,021 → 48,660 (+18.6%) | 58.5% → 66.3% | 17,042 → 16,391 (-3.8%) |
| Integrations · 2 · Codex | 75,258 → 84,349 (+12.1%) | 92.4% → 92.7% | 5,696 → 6,152 (+8.0%) |
| Integrations · 2 · Claude Code | 57,654 → 44,520 (-22.8%) | 67.8% → 63.7% | 18,568 → 16,165 (-12.9%) |
| Operations · 1 · Codex | 108,082 → 90,461 (-16.3%) | 93.7% → 89.1% | 6,786 → 9,848 (+45.1%) |
| Operations · 1 · Claude Code | 41,752 → 40,656 (-2.6%) | 56.9% → 69.5% | 17,996 → 12,388 (-31.2%) |
| Operations · 2 · Codex | 106,343 → 94,974 (-10.7%) | 93.1% → 92.2% | 7,314 → 7,406 (+1.3%) |
| Operations · 2 · Claude Code | 50,414 → 34,560 (-31.4%) | 65.4% → 65.5% | 17,443 → 11,915 (-31.7%) |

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
| Selection · Original | 16/16 | 32/32 | 108/112 | 108/112 | 6/16 | 10 | 16 |
| Selection · Transfer | 15/16 | 31/32 | 124/128 | 124/128 | 5/16 | 14 | 17 |
| Selection · Adapters | 14/16 | 29/32 | 104/128 | 108/128 | 11/16 | 19 | 17 |
| Selection · Integrations | 14/16 | 30/32 | 106/128 | 106/128 | 14/16 | 27 | 16 |
| Selection · Operations | 13/16 | 26/32 | 80/128 | 84/128 | 15/16 | 30 | 17 |

## Rate-limit header evidence

Each [first package](header-rows.json) can contribute eight complete definition rows and two column headings. A row counts when a cited span covers its entire original line. A heading includes the column names and alignment rule. The replay used the earlier agents’ exact requests. Live sessions allowed new wording.

| Run | Packages | Complete rows | Column headings |
|---|---:|---:|---:|
| Coverage live | 4 | 6/32 | 0/8 |
| Tables replay | 4 | 32/32 | 8/8 |
| Tables live | 4 | 32/32 | 8/8 |

## Webhook and lifecycle evidence

The [Tables](integration-evidence.json) and [Selection](selection-evidence.json) checks use the first package. They count three webhook header names per reference page and four event names per page in fully cited rows of the first lifecycle table. Two events can share a row. Replay holds the Tables requests fixed. Live sessions use each agent’s own wording. The answer score is separate.

| Check · run | OpenAI | Anthropic | Combined | Codex | Claude Code |
|---|---:|---:|---:|---:|---:|
| Webhook header names · Tables live | 12/12 | 0/12 | 12/24 | 6/12 | 6/12 |
| Webhook header names · Selection replay | 12/12 | 12/12 | 24/24 | 12/12 | 12/12 |
| Webhook header names · Selection live | 12/12 | 12/12 | 24/24 | 12/12 | 12/12 |
| Events in complete rows · Tables live | 3/16 | 12/16 | 15/32 | 6/16 | 9/16 |
| Events in complete rows · Selection replay | 3/16 | 12/16 | 15/32 | 6/16 | 9/16 |
| Events in complete rows · Selection live | 10/16 | 12/16 | 22/32 | 9/16 | 13/16 |

## Replay of fixed requests

The newer server repeated the earlier first requests with the same publisher index and budgets. Neither agent ran during replay. Text bytes measure the agent view. Indented rows show subsets of the preceding task set.

### Tables → Selection

[64 saved requests](selection-replay.json)

| Set | Guides | Terms | Text bytes | Passages |
|---|---:|---:|---:|---:|
| Original | 32 → 32 | 106 → 106 | 43,513 → 43,513 | 78 → 78 |
| Transfer | 32 → 32 | 128 → 128 | 48,448 → 48,448 | 94 → 94 |
| Adapters | 25 → 32 | 98 → 122 | 44,780 → 47,659 | 79 → 87 |
| ↳ Rate-limit headers only | 8 → 8 | 32 → 32 | 11,864 → 11,864 | 24 → 24 |
| Integrations | 25 → 30 | 89 → 104 | 45,418 → 46,525 | 71 → 72 |
| ↳ Webhook mapping only | 4 → 8 | 16 → 28 | 5,905 → 6,704 | 8 → 8 |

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

## Tables MCP → Selection MCP

These are separate live trials on common tickets. Search results, model responses, cache hits and network latency can change between builds.

| Task set and agent | Pairs | Correct | Uncached tokens | Seconds | Web calls |
|---|---:|---:|---:|---:|---:|
| Original · Codex | 8 | 64 → 64 | 9,140 → 4,800 (-47.5%) | 15.31 → 15.45 (+0.9%) | 6 → 7 |
| Original · Claude Code | 8 | 64 → 64 | 19,008 → 19,331 (+1.7%) | 7.69 → 8.56 (+11.2%) | 3 → 3 |
| Transfer · Codex | 8 | 64 → 64 | 6,839 → 5,508 (-19.5%) | 12.65 → 15.37 (+21.6%) | 2 → 9 |
| Transfer · Claude Code | 8 | 64 → 64 | 12,237 → 12,844 (+5.0%) | 6.63 → 7.13 (+7.5%) | 4 → 5 |
| Adapters · Codex | 8 | 64 → 64 | 8,986 → 5,539 (-38.4%) | 13.78 → 15.77 (+14.4%) | 5 → 8 |
| Adapters · Claude Code | 8 | 64 → 48 | 19,042 → 26,110 (+37.1%) | 8.88 → 9.49 (+6.9%) | 9 → 11 |
| Integrations · Codex | 8 | 64 → 64 | 6,786 → 5,757 (-15.2%) | 19.00 → 18.08 (-4.9%) | 16 → 13 |
| Integrations · Claude Code | 8 | 64 → 56 | 36,459 → 23,892 (-34.5%) | 13.90 → 13.14 (-5.5%) | 18 → 14 |
| All repeated tasks · Codex | 32 | 256 → 256 | 7,938 → 5,401 (-32.0%) | 15.18 → 16.17 (+6.5%) | 29 → 37 |
| ↳ Webhook mapping · Codex | 2 | 16 → 16 | 7,956 → 4,610 (-42.1%) | 22.92 → 20.12 (-12.2%) | 6 → 4 |
| All repeated tasks · Claude Code | 32 | 256 → 232 | 21,686 → 20,544 (-5.3%) | 9.27 → 9.58 (+3.3%) | 34 → 33 |
| ↳ Webhook mapping · Claude Code | 2 | 16 → 16 | 57,176 → 35,178 (-38.5%) | 19.24 → 14.90 (-22.6%) | 7 → 4 |

## Selection by task

| Task and agent | Pairs | Correct | Uncached tokens | Seconds | Web calls |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 2 | 16 → 16 | 5,270 → 3,260 (-38.1%) | 24.95 → 11.05 (-55.7%) | 10 → 0 |
| Out-of-order tool calls · Claude Code | 2 | 16 → 16 | 45,082 → 7,848 (-82.6%) | 8.71 → 5.52 (-36.6%) | 4 → 0 |
| Nightly batch sizing · Codex | 2 | 16 → 16 | 8,756 → 4,067 (-53.6%) | 15.72 → 12.36 (-21.4%) | 4 → 0 |
| Nightly batch sizing · Claude Code | 2 | 16 → 16 | 38,242 → 8,114 (-78.8%) | 11.99 → 5.12 (-57.3%) | 6 → 0 |
| Repository instructions · Codex | 2 | 16 → 16 | 6,752 → 6,588 (-2.4%) | 20.36 → 19.69 (-3.3%) | 7 → 4 |
| Repository instructions · Claude Code | 2 | 16 → 16 | 77,316 → 8,150 (-89.5%) | 21.80 → 5.29 (-75.8%) | 13 → 0 |
| Prompt cache telemetry · Codex | 2 | 16 → 16 | 9,796 → 5,286 (-46.0%) | 29.25 → 18.69 (-36.1%) | 9 → 3 |
| Prompt cache telemetry · Claude Code | 2 | 16 → 16 | 91,399 → 53,211 (-41.8%) | 24.14 → 18.30 (-24.2%) | 6 → 3 |
| Streaming event handling · Codex | 2 | 16 → 16 | 4,680 → 3,444 (-26.4%) | 24.84 → 12.99 (-47.7%) | 8 → 0 |
| Streaming event handling · Claude Code | 2 | 16 → 16 | 97,461 → 8,066 (-91.7%) | 22.55 → 5.39 (-76.1%) | 10 → 0 |
| PDF input adapters · Codex | 2 | 16 → 16 | 10,080 → 6,496 (-35.6%) | 21.35 → 14.11 (-33.9%) | 8 → 1 |
| PDF input adapters · Claude Code | 2 | 16 → 16 | 40,248 → 8,448 (-79.0%) | 15.99 → 5.23 (-67.3%) | 9 → 0 |
| API error routing · Codex | 2 | 16 → 16 | 7,196 → 4,248 (-41.0%) | 18.31 → 11.24 (-38.6%) | 6 → 0 |
| API error routing · Claude Code | 2 | 8 → 16 | 45,043 → 8,458 (-81.2%) | 24.77 → 5.71 (-76.9%) | 13 → 0 |
| Interrupted batch recovery · Codex | 2 | 16 → 16 | 5,478 → 7,844 (+43.2%) | 22.87 → 23.15 (+1.2%) | 8 → 8 |
| Interrupted batch recovery · Claude Code | 2 | 16 → 16 | 77,782 → 26,402 (-66.1%) | 20.55 → 12.19 (-40.7%) | 12 → 5 |
| Vision request adapters · Codex | 2 | 16 → 16 | 7,556 → 4,308 (-43.0%) | 18.72 → 15.97 (-14.7%) | 6 → 2 |
| Vision request adapters · Claude Code | 2 | 16 → 0 | 26,957 → 30,039 (+11.4%) | 10.76 → 12.91 (+19.9%) | 6 → 7 |
| Structured response validation · Codex | 2 | 16 → 16 | 5,490 → 6,277 (+14.3%) | 20.43 → 17.45 (-14.6%) | 7 → 3 |
| Structured response validation · Claude Code | 2 | 16 → 16 | 89,399 → 51,112 (-42.8%) | 17.66 → 12.32 (-30.2%) | 8 → 3 |
| Web search citation parser · Codex | 2 | 16 → 16 | 10,653 → 5,795 (-45.6%) | 15.22 → 15.85 (+4.1%) | 3 → 2 |
| Web search citation parser · Claude Code | 2 | 16 → 16 | 72,994 → 15,091 (-79.3%) | 16.10 → 6.73 (-58.2%) | 8 → 1 |
| Rate limit response headers · Codex | 2 | 16 → 16 | 8,810 → 5,774 (-34.5%) | 16.14 → 13.80 (-14.5%) | 4 → 1 |
| Rate limit response headers · Claude Code | 2 | 16 → 16 | 30,738 → 8,199 (-73.3%) | 8.61 → 6.01 (-30.2%) | 4 → 0 |
| Webhook receiver mapping · Codex | 2 | 16 → 16 | 6,816 → 4,610 (-32.4%) | 18.07 → 20.12 (+11.3%) | 6 → 4 |
| Webhook receiver mapping · Claude Code | 2 | 16 → 16 | 77,196 → 35,178 (-54.4%) | 17.17 → 14.90 (-13.2%) | 10 → 4 |
| Lifecycle event routing · Codex | 2 | 16 → 16 | 8,604 → 5,234 (-39.2%) | 14.80 → 15.72 (+6.2%) | 4 → 2 |
| Lifecycle event routing · Claude Code | 2 | 16 → 16 | 100,326 → 8,927 (-91.1%) | 20.11 → 5.91 (-70.6%) | 8 → 0 |
| Remote MCP configuration · Codex | 2 | 16 → 16 | 8,942 → 6,474 (-27.6%) | 16.44 → 17.08 (+3.9%) | 5 → 3 |
| Remote MCP configuration · Claude Code | 2 | 16 → 8 | 70,186 → 12,713 (-81.9%) | 20.58 → 14.77 (-28.2%) | 12 → 6 |
| Deferred tool discovery · Codex | 2 | 16 → 16 | 5,674 → 6,710 (+18.3%) | 17.78 → 19.38 (+9.0%) | 4 → 4 |
| Deferred tool discovery · Claude Code | 2 | 16 → 16 | 53,868 → 38,748 (-28.1%) | 14.80 → 16.98 (+14.7%) | 6 → 4 |
| Sandbox result adapter · Codex | 2 | 16 → 16 | 7,099 → 7,354 (+3.6%) | 20.37 → 18.58 (-8.8%) | 5 → 4 |
| Sandbox result adapter · Claude Code | 2 | 8 → 16 | 43,590 → 9,568 (-78.1%) | 17.77 → 7.69 (-56.7%) | 10 → 1 |
| Conversation compaction control · Codex | 2 | 16 → 16 | 10,092 → 10,651 (+5.5%) | 29.41 → 22.86 (-22.3%) | 13 → 6 |
| Conversation compaction control · Claude Code | 2 | 16 → 16 | 99,316 → 26,244 (-73.6%) | 19.26 → 16.62 (-13.7%) | 8 → 2 |
| Reusable workflow controls · Codex | 2 | 16 → 16 | 5,852 → 8,354 (+42.8%) | 18.91 → 17.20 (-9.0%) | 6 → 3 |
| Reusable workflow controls · Claude Code | 2 | 16 → 16 | 94,895 → 95,026 (+0.1%) | 21.39 → 19.47 (-9.0%) | 9 → 6 |
| Fast request routing telemetry · Codex | 2 | 16 → 16 | 6,916 → 9,780 (+41.4%) | 21.74 → 20.53 (-5.6%) | 7 → 4 |
| Fast request routing telemetry · Claude Code | 2 | 16 → 16 | 60,706 → 27,123 (-55.3%) | 18.62 → 10.88 (-41.6%) | 8 → 4 |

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
| Selection · Original · 1 · Codex | 4 | 32 → 32 | 8,319 → 4,035 (-51.5%) | 21.57 → 14.98 (-30.6%) | 14 → 4 |
| Selection · Original · 1 · Claude Code | 4 | 32 → 32 | 63,332 → 14,530 (-77.1%) | 15.35 → 9.00 (-41.4%) | 15 → 1 |
| Selection · Original · 2 · Codex | 4 | 32 → 32 | 6,968 → 5,566 (-20.1%) | 23.57 → 15.92 (-32.5%) | 16 → 3 |
| Selection · Original · 2 · Claude Code | 4 | 32 → 32 | 62,688 → 24,131 (-61.5%) | 17.97 → 8.11 (-54.9%) | 14 → 2 |
| Selection · Transfer · 1 · Codex | 4 | 32 → 32 | 6,517 → 6,071 (-6.8%) | 21.80 → 15.41 (-29.3%) | 16 → 4 |
| Selection · Transfer · 1 · Claude Code | 4 | 24 → 32 | 67,824 → 13,155 (-80.6%) | 22.30 → 7.21 (-67.7%) | 22 → 3 |
| Selection · Transfer · 2 · Codex | 4 | 32 → 32 | 7,200 → 4,945 (-31.3%) | 21.89 → 15.33 (-29.9%) | 14 → 5 |
| Selection · Transfer · 2 · Claude Code | 4 | 32 → 32 | 62,444 → 12,533 (-79.9%) | 19.64 → 7.05 (-64.1%) | 22 → 2 |
| Selection · Adapters · 1 · Codex | 4 | 32 → 32 | 7,831 → 4,230 (-46.0%) | 17.46 → 15.17 (-13.1%) | 10 → 3 |
| Selection · Adapters · 1 · Claude Code | 4 | 32 → 24 | 54,946 → 26,348 (-52.0%) | 13.39 → 9.09 (-32.1%) | 13 → 5 |
| Selection · Adapters · 2 · Codex | 4 | 32 → 32 | 8,424 → 6,848 (-18.7%) | 17.80 → 16.37 (-8.1%) | 10 → 5 |
| Selection · Adapters · 2 · Claude Code | 4 | 32 → 24 | 55,098 → 25,872 (-53.0%) | 13.18 → 9.89 (-25.0%) | 13 → 6 |
| Selection · Integrations · 1 · Codex | 4 | 32 → 32 | 9,018 → 5,004 (-44.5%) | 17.59 → 18.47 (+5.0%) | 10 → 6 |
| Selection · Integrations · 1 · Claude Code | 4 | 32 → 32 | 69,922 → 24,074 (-65.6%) | 15.85 → 12.89 (-18.6%) | 16 → 7 |
| Selection · Integrations · 2 · Codex | 4 | 32 → 32 | 6,001 → 6,510 (+8.5%) | 15.96 → 17.68 (+10.8%) | 9 → 7 |
| Selection · Integrations · 2 · Claude Code | 4 | 32 → 24 | 80,865 → 23,710 (-70.7%) | 20.48 → 13.39 (-34.6%) | 20 → 7 |
| Selection · Operations · 1 · Codex | 4 | 32 → 32 | 7,226 → 10,248 (+41.8%) | 21.55 → 19.39 (-10.0%) | 15 → 8 |
| Selection · Operations · 1 · Claude Code | 4 | 32 → 32 | 74,447 → 39,846 (-46.5%) | 16.67 → 14.37 (-13.8%) | 16 → 7 |
| Selection · Operations · 2 · Codex | 4 | 32 → 32 | 7,754 → 7,821 (+0.9%) | 23.67 → 20.19 (-14.7%) | 16 → 9 |
| Selection · Operations · 2 · Claude Code | 4 | 24 → 32 | 74,807 → 39,134 (-47.7%) | 21.86 → 12.95 (-40.7%) | 19 → 6 |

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
- Selection · Transfer · round 1 · Claude Code · web · errors scored 0/8. The JSON after a preface matched all eight fields.
- Selection · Adapters · round 1 · Claude Code · mcp · images scored 0/8. The JSON after a preface matched all eight fields.
- Selection · Adapters · round 2 · Claude Code · mcp · images scored 0/8. The JSON after a preface matched all eight fields.
- Selection · Integrations · round 2 · Claude Code · mcp · connector scored 0/8. The JSON after a preface matched all eight fields.
- Selection · Operations · round 2 · Claude Code · web · execution scored 0/8. The JSON after a preface matched all eight fields.
