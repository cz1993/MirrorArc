# Documentation MCP results

[Method and findings](README.md) · [Every paired run](ROUNDS.md) · [Measured sessions](measurements.json) · [Prompts and answer keys](tasks.json)

736 sessions across 46 rounds and 8 builds. Each pair runs one ticket with the same agent in both modes.

Read each row from web only to web plus MirrorArc, except in the build comparisons. Checks and native web calls are totals. Each session has eight checks. Tokens and seconds are means per session. Percentages use unrounded totals. Negative means less.

## Fields compared with web only

| Task set and agent | Pairs | Correct | Uncached tokens | Seconds | Web calls |
|---|---:|---:|---:|---:|---:|
| Original · Codex | 8 | 64 → 64 | 8,236 → 7,441 (-9.7%) | 19.59 → 16.04 (-18.1%) | 28 → 10 |
| Original · Claude Code | 8 | 64 → 64 | 70,254 → 19,457 (-72.3%) | 21.67 → 8.38 (-61.3%) | 31 → 3 |
| Transfer · Codex | 8 | 64 → 64 | 6,906 → 6,110 (-11.5%) | 23.38 → 13.12 (-43.9%) | 27 → 2 |
| Transfer · Claude Code | 8 | 48 → 64 | 67,094 → 10,603 (-84.2%) | 21.46 → 6.45 (-70.0%) | 49 → 3 |
| Adapters · Codex | 8 | 64 → 64 | 8,059 → 6,112 (-24.2%) | 18.37 → 18.64 (+1.5%) | 20 → 15 |
| Adapters · Claude Code | 8 | 64 → 64 | 63,126 → 32,630 (-48.3%) | 15.24 → 12.16 (-20.2%) | 30 → 13 |
| Integrations · Codex | 8 | 64 → 64 | 8,208 → 8,045 (-2.0%) | 16.61 → 16.52 (-0.6%) | 20 → 12 |
| Integrations · Claude Code | 8 | 64 → 64 | 79,470 → 29,635 (-62.7%) | 20.14 → 11.64 (-42.2%) | 34 → 8 |
| Operations · Codex | 8 | 64 → 64 | 8,281 → 8,702 (+5.1%) | 23.18 → 17.65 (-23.8%) | 30 → 13 |
| Operations · Claude Code | 8 | 64 → 64 | 79,463 → 33,242 (-58.2%) | 19.34 → 11.39 (-41.1%) | 34 → 12 |
| Interfaces · Codex | 8 | 64 → 64 | 8,137 → 5,924 (-27.2%) | 20.02 → 18.37 (-8.3%) | 27 → 13 |
| Interfaces · Claude Code | 8 | 64 → 64 | 74,348 → 31,602 (-57.5%) | 20.45 → 12.81 (-37.3%) | 40 → 15 |
| All repeated tasks · Codex | 40 | 320 → 320 | 7,938 → 7,282 (-8.3%) | 20.23 → 16.39 (-19.0%) | 125 → 52 |
| All repeated tasks · Claude Code | 40 | 304 → 320 | 71,882 → 25,114 (-65.1%) | 19.57 → 10.00 (-48.9%) | 178 → 39 |
| All tested sets · Codex | 48 | 384 → 384 | 7,971 → 7,056 (-11.5%) | 20.19 → 16.72 (-17.2%) | 152 → 65 |
| All tested sets · Claude Code | 48 | 368 → 384 | 72,293 → 26,195 (-63.8%) | 19.72 → 10.47 (-46.9%) | 218 → 54 |

## Consistency and helper usage

Each win compares one ticket and repetition. Ties are excluded from the win count. Main and helper figures are uncached tokens per session. Codex reports one total.

| Set and agent | Token wins | Time wins | Main model | Helpers |
|---|---:|---:|---:|---:|
| Original · Codex | 4/8 | 7/8 | 8,236 → 7,441 (-9.7%) | — |
| Original · Claude Code | 8/8 | 8/8 | 16,208 → 8,841 (-45.5%) | 54,046 → 10,616 |
| Transfer · Codex | 5/8 | 8/8 | 6,906 → 6,110 (-11.5%) | — |
| Transfer · Claude Code | 8/8 | 8/8 | 18,052 → 10,603 (-41.3%) | 49,042 → 0 |
| Adapters · Codex | 5/8 | 3/8 | 8,059 → 6,112 (-24.2%) | — |
| Adapters · Claude Code | 8/8 | 6/8 | 21,390 → 18,516 (-13.4%) | 41,736 → 14,115 |
| Integrations · Codex | 4/8 | 4/8 | 8,208 → 8,045 (-2.0%) | — |
| Integrations · Claude Code | 8/8 | 8/8 | 19,141 → 11,010 (-42.5%) | 60,329 → 18,625 |
| Operations · Codex | 3/8 | 7/8 | 8,281 → 8,702 (+5.1%) | — |
| Operations · Claude Code | 8/8 | 8/8 | 18,144 → 12,752 (-29.7%) | 61,319 → 20,491 |
| Interfaces · Codex | 6/8 | 5/8 | 8,137 → 5,924 (-27.2%) | — |
| Interfaces · Claude Code | 8/8 | 7/8 | 19,313 → 10,267 (-46.8%) | 55,035 → 21,335 |

## Cache reads by round

A smaller input can still leave more uncached tokens if the client records fewer cache reads. The share is total cache reads divided by total main input within each mode. These figures exclude output and helpers.

| Set · round · agent | Mean input | Cache read share | Mean uncached input |
|---|---:|---:|---:|
| Original · 1 · Codex | 99,682 → 76,125 (-23.6%) | 92.6% → 91.3% | 7,372 → 6,630 (-10.1%) |
| Original · 1 · Claude Code | 38,694 → 22,574 (-41.7%) | 61.5% → 61.8% | 14,902 → 8,634 (-42.1%) |
| Original · 2 · Codex | 87,745 → 69,691 (-20.6%) | 90.6% → 89.1% | 8,282 → 7,593 (-8.3%) |
| Original · 2 · Claude Code | 43,337 → 22,508 (-48.1%) | 63.1% → 64.6% | 15,985 → 7,958 (-50.2%) |
| Transfer · 1 · Codex | 92,223 → 55,386 (-39.9%) | 93.2% → 89.9% | 6,228 → 5,606 (-10.0%) |
| Transfer · 1 · Claude Code | 59,363 → 33,030 (-44.4%) | 71.6% → 63.2% | 16,882 → 12,148 (-28.0%) |
| Transfer · 2 · Codex | 112,136 → 52,637 (-53.1%) | 94.1% → 88.4% | 6,617 → 6,104 (-7.8%) |
| Transfer · 2 · Claude Code | 65,756 → 19,857 (-69.8%) | 74.1% → 59.8% | 17,002 → 7,983 (-53.0%) |
| Adapters · 1 · Codex | 79,913 → 92,164 (+15.3%) | 91.0% → 94.1% | 7,200 → 5,454 (-24.3%) |
| Adapters · 1 · Claude Code | 39,889 → 62,830 (+57.5%) | 53.2% → 68.5% | 18,656 → 19,792 (+6.1%) |
| Adapters · 2 · Codex | 78,992 → 79,019 (+0.0%) | 89.6% → 92.4% | 8,226 → 6,011 (-26.9%) |
| Adapters · 2 · Claude Code | 46,693 → 39,008 (-16.5%) | 51.3% → 59.6% | 22,733 → 15,745 (-30.7%) |
| Integrations · 1 · Codex | 75,802 → 89,012 (+17.4%) | 90.8% → 89.2% | 6,996 → 9,642 (+37.8%) |
| Integrations · 1 · Claude Code | 45,034 → 34,444 (-23.5%) | 60.2% → 64.9% | 17,902 → 12,101 (-32.4%) |
| Integrations · 2 · Codex | 77,307 → 69,614 (-10.0%) | 88.6% → 91.8% | 8,782 → 5,720 (-34.9%) |
| Integrations · 2 · Claude Code | 47,196 → 28,408 (-39.8%) | 60.3% → 69.9% | 18,760 → 8,554 (-54.4%) |
| Operations · 1 · Codex | 100,665 → 84,759 (-15.8%) | 95.1% → 89.7% | 4,944 → 8,718 (+76.3%) |
| Operations · 1 · Claude Code | 39,228 → 37,796 (-3.7%) | 59.9% → 67.4% | 15,712 → 12,322 (-21.6%) |
| Operations · 2 · Codex | 109,344 → 79,882 (-26.9%) | 90.2% → 90.0% | 10,682 → 7,968 (-25.4%) |
| Operations · 2 · Claude Code | 47,452 → 31,336 (-34.0%) | 59.9% → 62.4% | 19,007 → 11,779 (-38.0%) |
| Interfaces · 1 · Codex | 96,545 → 79,398 (-17.8%) | 90.8% → 93.4% | 8,852 → 5,220 (-41.0%) |
| Interfaces · 1 · Claude Code | 51,325 → 34,484 (-32.8%) | 65.5% → 74.1% | 17,712 → 8,944 (-49.5%) |
| Interfaces · 2 · Codex | 84,503 → 80,460 (-4.8%) | 92.2% → 92.8% | 6,550 → 5,786 (-11.7%) |
| Interfaces · 2 · Claude Code | 51,368 → 44,435 (-13.5%) | 63.4% → 77.6% | 18,818 → 9,933 (-47.2%) |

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
| Fields · Original | 16/16 | 32/32 | 109/112 | 109/112 | 8/16 | 13 | 16 |
| Fields · Transfer | 16/16 | 32/32 | 128/128 | 128/128 | 3/16 | 5 | 16 |
| Fields · Adapters | 13/16 | 29/32 | 106/128 | 106/128 | 13/16 | 28 | 17 |
| Fields · Integrations | 12/16 | 28/32 | 102/128 | 102/128 | 13/16 | 20 | 17 |
| Fields · Operations | 12/16 | 24/32 | 81/128 | 89/128 | 15/16 | 25 | 16 |
| Fields · Interfaces | 6/16 | 21/32 | 72/128 | 89/128 | 14/16 | 28 | 17 |

## Webhook JSON field evidence

Each [first package](fields-evidence.json) can supply six header names, one OpenAI event type and one standalone Anthropic `id`. The final column requires the complete line linking the event’s `id` to `webhook-id` on the pinned Anthropic page. This extra check does not affect the eight answer checks. Replay reuses the Selection requests.

| Run | Headers | Event type | Standalone `id` | ID linked to header |
|---|---:|---:|---:|---:|
| Selection live | 24/24 | 4/4 | 0/4 | 0/4 |
| Fields replay | 24/24 | 4/4 | 4/4 | 4/4 |
| Fields live | 24/24 | 4/4 | 4/4 | 4/4 |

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

Each comparison holds the first requests, publisher files and budgets fixed. Neither agent ran during replay. Text bytes measure the agent view. Indented rows show subsets of the preceding task set.

### Selection → Fields on Selection requests

[80 saved requests](fields-replay.json)

Both builds returned byte-identical packages on 74/80 requests when given the same source bytes and timestamps.

| Set | Guides | Terms | Text bytes | Passages |
|---|---:|---:|---:|---:|
| Original | 32 → 32 | 108 → 108 | 43,239 → 43,239 | 74 → 74 |
| Transfer | 31 → 31 | 124 → 124 | 49,358 → 49,358 | 96 → 96 |
| Adapters | 29 → 29 | 104 → 104 | 45,551 → 45,551 | 84 → 84 |
| ↳ Rate-limit headers only | 8 → 8 | 32 → 32 | 11,864 → 11,864 | 24 → 24 |
| Integrations | 30 → 30 | 106 → 110 | 47,111 → 47,895 | 74 → 78 |
| ↳ Webhook mapping only | 8 → 8 | 28 → 32 | 6,704 → 7,488 | 8 → 12 |
| Operations | 26 → 26 | 80 → 83 | 42,492 → 43,238 | 74 → 74 |

### Selection → Fields on Fields requests

[96 saved requests](fields-recheck.json)

Both builds returned byte-identical packages on 91/96 requests when given the same source bytes and timestamps.

| Set | Guides | Terms | Text bytes | Passages |
|---|---:|---:|---:|---:|
| Original | 32 → 32 | 109 → 109 | 43,069 → 43,069 | 75 → 75 |
| Transfer | 32 → 32 | 128 → 128 | 50,736 → 50,736 | 97 → 97 |
| Adapters | 29 → 29 | 106 → 106 | 48,902 → 50,362 | 87 → 89 |
| ↳ Rate-limit headers only | 8 → 8 | 32 → 32 | 11,864 → 11,864 | 24 → 24 |
| Integrations | 28 → 28 | 98 → 102 | 43,843 → 44,627 | 68 → 72 |
| ↳ Webhook mapping only | 8 → 8 | 28 → 32 | 6,704 → 7,488 | 8 → 12 |
| Operations | 24 → 24 | 81 → 81 | 40,881 → 40,881 | 67 → 67 |
| Interfaces | 21 → 21 | 72 → 72 | 45,266 → 45,266 | 75 → 75 |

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

## Selection MCP → Fields MCP

These are separate live trials on common tickets. Search results, model responses, cache hits and network latency can change between builds.

| Task set and agent | Pairs | Correct | Uncached tokens | Seconds | Web calls |
|---|---:|---:|---:|---:|---:|
| Original · Codex | 8 | 64 → 64 | 4,800 → 7,441 (+55.0%) | 15.45 → 16.04 (+3.8%) | 7 → 10 |
| Original · Claude Code | 8 | 64 → 64 | 19,331 → 19,457 (+0.7%) | 8.56 → 8.38 (-2.0%) | 3 → 3 |
| Transfer · Codex | 8 | 64 → 64 | 5,508 → 6,110 (+10.9%) | 15.37 → 13.12 (-14.7%) | 9 → 2 |
| Transfer · Claude Code | 8 | 64 → 64 | 12,844 → 10,603 (-17.4%) | 7.13 → 6.45 (-9.5%) | 5 → 3 |
| Adapters · Codex | 8 | 64 → 64 | 5,539 → 6,112 (+10.4%) | 15.77 → 18.64 (+18.2%) | 8 → 15 |
| Adapters · Claude Code | 8 | 48 → 64 | 26,110 → 32,630 (+25.0%) | 9.49 → 12.16 (+28.1%) | 11 → 13 |
| Integrations · Codex | 8 | 64 → 64 | 5,757 → 8,045 (+39.7%) | 18.08 → 16.52 (-8.6%) | 13 → 12 |
| Integrations · Claude Code | 8 | 56 → 64 | 23,892 → 29,635 (+24.0%) | 13.14 → 11.64 (-11.5%) | 14 → 8 |
| Operations · Codex | 8 | 64 → 64 | 9,035 → 8,702 (-3.7%) | 19.79 → 17.65 (-10.8%) | 17 → 13 |
| Operations · Claude Code | 8 | 64 → 64 | 39,490 → 33,242 (-15.8%) | 13.66 → 11.39 (-16.7%) | 13 → 12 |
| All repeated tasks · Codex | 40 | 320 → 320 | 6,128 → 7,282 (+18.8%) | 16.89 → 16.39 (-3.0%) | 54 → 52 |
| ↳ Webhook mapping · Codex | 2 | 16 → 16 | 4,610 → 10,946 (+137.5%) | 20.12 → 14.31 (-28.9%) | 4 → 2 |
| All repeated tasks · Claude Code | 40 | 296 → 320 | 24,333 → 25,114 (+3.2%) | 10.40 → 10.00 (-3.8%) | 46 → 39 |
| ↳ Webhook mapping · Claude Code | 2 | 16 → 16 | 35,178 → 20,361 (-42.1%) | 14.90 → 14.49 (-2.8%) | 4 → 2 |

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
| All repeated tasks · Codex | 24 | 192 → 192 | 7,872 → 8,322 (+5.7%) | 15.87 → 13.91 (-12.3%) | 25 → 13 |
| All repeated tasks · Claude Code | 24 | 184 → 192 | 26,358 → 16,762 (-36.4%) | 10.85 → 7.73 (-28.7%) | 33 → 16 |

## Compact MCP → Coverage MCP

These are separate live trials on common tickets. Search results, model responses, cache hits and network latency can change between builds.

| Task set and agent | Pairs | Correct | Uncached tokens | Seconds | Web calls |
|---|---:|---:|---:|---:|---:|
| Original · Codex | 8 | 64 → 64 | 7,765 → 8,364 (+7.7%) | 17.09 → 15.60 (-8.8%) | 9 → 9 |
| Original · Claude Code | 8 | 64 → 64 | 25,555 → 19,196 (-24.9%) | 11.64 → 8.20 (-29.5%) | 7 → 3 |
| Transfer · Codex | 8 | 64 → 64 | 11,217 → 10,480 (-6.6%) | 23.48 → 15.85 (-32.5%) | 23 → 7 |
| Transfer · Claude Code | 8 | 48 → 56 | 40,619 → 22,418 (-44.8%) | 17.41 → 11.13 (-36.1%) | 36 → 14 |
| All repeated tasks · Codex | 16 | 128 → 128 | 9,491 → 9,422 (-0.7%) | 20.29 → 15.72 (-22.5%) | 32 → 16 |
| All repeated tasks · Claude Code | 16 | 112 → 120 | 33,087 → 20,807 (-37.1%) | 14.53 → 9.67 (-33.4%) | 43 → 17 |

## Fields by task

| Task and agent | Pairs | Correct | Uncached tokens | Seconds | Web calls |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 2 | 16 → 16 | 8,206 → 7,734 (-5.8%) | 20.71 → 13.94 (-32.7%) | 8 → 2 |
| Out-of-order tool calls · Claude Code | 2 | 16 → 16 | 45,374 → 7,938 (-82.5%) | 9.45 → 5.07 (-46.4%) | 4 → 0 |
| Nightly batch sizing · Codex | 2 | 16 → 16 | 6,738 → 6,036 (-10.4%) | 15.39 → 13.15 (-14.5%) | 4 → 1 |
| Nightly batch sizing · Claude Code | 2 | 16 → 16 | 36,947 → 8,134 (-78.0%) | 14.76 → 5.66 (-61.6%) | 7 → 0 |
| Repository instructions · Codex | 2 | 16 → 16 | 7,683 → 8,622 (+12.2%) | 19.98 → 16.07 (-19.6%) | 7 → 3 |
| Repository instructions · Claude Code | 2 | 16 → 16 | 74,153 → 9,597 (-87.1%) | 17.89 → 5.98 (-66.6%) | 11 → 0 |
| Prompt cache telemetry · Codex | 2 | 16 → 16 | 10,319 → 7,372 (-28.6%) | 22.28 → 20.98 (-5.8%) | 9 → 4 |
| Prompt cache telemetry · Claude Code | 2 | 16 → 16 | 124,544 → 52,160 (-58.1%) | 44.57 → 16.82 (-62.3%) | 9 → 3 |
| Streaming event handling · Codex | 2 | 16 → 16 | 6,554 → 5,429 (-17.2%) | 27.45 → 13.43 (-51.1%) | 8 → 0 |
| Streaming event handling · Claude Code | 2 | 16 → 16 | 75,996 → 8,088 (-89.4%) | 17.35 → 5.55 (-68.0%) | 9 → 0 |
| PDF input adapters · Codex | 2 | 16 → 16 | 5,730 → 5,760 (+0.5%) | 20.91 → 11.91 (-43.1%) | 6 → 0 |
| PDF input adapters · Claude Code | 2 | 8 → 16 | 43,722 → 8,502 (-80.6%) | 19.91 → 5.68 (-71.4%) | 14 → 0 |
| API error routing · Codex | 2 | 16 → 16 | 7,546 → 5,685 (-24.7%) | 22.56 → 11.36 (-49.6%) | 8 → 0 |
| API error routing · Claude Code | 2 | 16 → 16 | 76,462 → 8,396 (-89.0%) | 26.91 → 5.60 (-79.2%) | 12 → 0 |
| Interrupted batch recovery · Codex | 2 | 16 → 16 | 7,794 → 7,564 (-2.9%) | 22.59 → 15.77 (-30.2%) | 5 → 2 |
| Interrupted batch recovery · Claude Code | 2 | 8 → 16 | 72,198 → 17,424 (-75.9%) | 21.69 → 8.96 (-58.7%) | 14 → 3 |
| Vision request adapters · Codex | 2 | 16 → 16 | 6,054 → 4,394 (-27.4%) | 22.87 → 17.39 (-24.0%) | 6 → 4 |
| Vision request adapters · Claude Code | 2 | 16 → 16 | 58,856 → 49,298 (-16.2%) | 17.50 → 22.22 (+27.0%) | 10 → 8 |
| Structured response validation · Codex | 2 | 16 → 16 | 8,151 → 6,588 (-19.2%) | 20.97 → 21.01 (+0.2%) | 7 → 4 |
| Structured response validation · Claude Code | 2 | 16 → 16 | 89,318 → 57,766 (-35.3%) | 17.39 → 14.13 (-18.7%) | 8 → 4 |
| Web search citation parser · Codex | 2 | 16 → 16 | 6,741 → 9,041 (+34.1%) | 14.91 → 16.99 (+14.0%) | 4 → 3 |
| Web search citation parser · Claude Code | 2 | 16 → 16 | 56,774 → 15,246 (-73.1%) | 14.47 → 6.63 (-54.2%) | 6 → 1 |
| Rate limit response headers · Codex | 2 | 16 → 16 | 11,292 → 4,425 (-60.8%) | 14.73 → 19.15 (+30.0%) | 3 → 4 |
| Rate limit response headers · Claude Code | 2 | 16 → 16 | 47,556 → 8,212 (-82.7%) | 11.59 → 5.67 (-51.1%) | 6 → 0 |
| Webhook receiver mapping · Codex | 2 | 16 → 16 | 10,707 → 10,946 (+2.2%) | 16.78 → 14.31 (-14.7%) | 5 → 2 |
| Webhook receiver mapping · Claude Code | 2 | 16 → 16 | 79,434 → 20,361 (-74.4%) | 20.85 → 14.49 (-30.5%) | 9 → 2 |
| Lifecycle event routing · Codex | 2 | 16 → 16 | 9,356 → 10,260 (+9.7%) | 16.83 → 16.85 (+0.1%) | 5 → 3 |
| Lifecycle event routing · Claude Code | 2 | 16 → 16 | 110,228 → 65,059 (-41.0%) | 21.53 → 13.80 (-35.9%) | 7 → 3 |
| Remote MCP configuration · Codex | 2 | 16 → 16 | 6,996 → 5,150 (-26.4%) | 17.78 → 19.08 (+7.3%) | 6 → 5 |
| Remote MCP configuration · Claude Code | 2 | 16 → 16 | 56,114 → 9,441 (-83.2%) | 17.89 → 7.91 (-55.8%) | 10 → 1 |
| Deferred tool discovery · Codex | 2 | 16 → 16 | 5,772 → 5,824 (+0.9%) | 15.07 → 15.83 (+5.1%) | 4 → 2 |
| Deferred tool discovery · Claude Code | 2 | 16 → 16 | 72,106 → 23,678 (-67.2%) | 20.30 → 10.35 (-49.0%) | 8 → 2 |
| Sandbox result adapter · Codex | 2 | 16 → 16 | 8,068 → 6,957 (-13.8%) | 23.14 → 19.61 (-15.2%) | 7 → 4 |
| Sandbox result adapter · Claude Code | 2 | 16 → 16 | 48,776 → 10,087 (-79.3%) | 18.17 → 8.54 (-53.0%) | 10 → 2 |
| Conversation compaction control · Codex | 2 | 16 → 16 | 7,946 → 11,860 (+49.3%) | 29.67 → 13.39 (-54.9%) | 11 → 2 |
| Conversation compaction control · Claude Code | 2 | 16 → 16 | 104,578 → 25,946 (-75.2%) | 19.45 → 13.58 (-30.2%) | 8 → 2 |
| Reusable workflow controls · Codex | 2 | 16 → 16 | 7,984 → 6,402 (-19.8%) | 21.29 → 20.68 (-2.9%) | 6 → 4 |
| Reusable workflow controls · Claude Code | 2 | 16 → 16 | 103,346 → 69,760 (-32.5%) | 18.56 → 11.97 (-35.5%) | 8 → 4 |
| Fast request routing telemetry · Codex | 2 | 16 → 16 | 9,126 → 9,590 (+5.1%) | 18.61 → 16.93 (-9.0%) | 6 → 3 |
| Fast request routing telemetry · Claude Code | 2 | 16 → 16 | 61,150 → 27,177 (-55.6%) | 21.17 → 11.45 (-45.9%) | 8 → 4 |
| Reasoning budget telemetry · Codex | 2 | 16 → 16 | 9,691 → 4,185 (-56.8%) | 19.07 → 15.69 (-17.7%) | 7 → 2 |
| Reasoning budget telemetry · Claude Code | 2 | 16 → 16 | 70,473 → 38,094 (-45.9%) | 17.14 → 12.31 (-28.2%) | 6 → 2 |
| Document evidence parser · Codex | 2 | 16 → 16 | 5,936 → 4,991 (-15.9%) | 18.61 → 18.30 (-1.7%) | 5 → 3 |
| Document evidence parser · Claude Code | 2 | 16 → 16 | 61,862 → 16,786 (-72.9%) | 23.43 → 10.29 (-56.1%) | 12 → 3 |
| Programmatic function dispatch · Codex | 2 | 16 → 16 | 9,709 → 8,364 (-13.8%) | 19.84 → 15.93 (-19.7%) | 7 → 3 |
| Programmatic function dispatch · Claude Code | 2 | 16 → 16 | 78,440 → 11,355 (-85.5%) | 23.39 → 10.45 (-55.3%) | 14 → 4 |
| Conversation continuation adapter · Codex | 2 | 16 → 16 | 7,214 → 6,155 (-14.7%) | 22.58 → 23.55 (+4.3%) | 8 → 5 |
| Conversation continuation adapter · Claude Code | 2 | 16 → 16 | 86,618 → 60,174 (-30.5%) | 17.83 → 18.20 (+2.0%) | 8 → 6 |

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
| Fields · Original · 1 · Codex | 4 | 32 → 32 | 7,791 → 6,978 (-10.4%) | 20.14 → 17.80 (-11.6%) | 14 → 6 |
| Fields · Original · 1 · Claude Code | 4 | 32 → 32 | 65,770 → 15,116 (-77.0%) | 20.40 → 9.03 (-55.7%) | 14 → 1 |
| Fields · Original · 2 · Codex | 4 | 32 → 32 | 8,682 → 7,904 (-9.0%) | 19.04 → 14.27 (-25.0%) | 14 → 4 |
| Fields · Original · 2 · Claude Code | 4 | 32 → 32 | 74,739 → 23,799 (-68.2%) | 22.93 → 7.73 (-66.3%) | 17 → 2 |
| Fields · Transfer · 1 · Codex | 4 | 32 → 32 | 6,690 → 5,864 (-12.4%) | 21.94 → 12.61 (-42.5%) | 13 → 1 |
| Fields · Transfer · 1 · Claude Code | 4 | 32 → 32 | 69,003 → 12,731 (-81.6%) | 21.69 → 7.22 (-66.7%) | 24 → 3 |
| Fields · Transfer · 2 · Codex | 4 | 32 → 32 | 7,121 → 6,355 (-10.8%) | 24.82 → 13.63 (-45.1%) | 14 → 1 |
| Fields · Transfer · 2 · Claude Code | 4 | 16 → 32 | 65,186 → 8,474 (-87.0%) | 21.24 → 5.68 (-73.3%) | 25 → 0 |
| Fields · Adapters · 1 · Codex | 4 | 32 → 32 | 7,542 → 5,875 (-22.1%) | 18.13 → 19.59 (+8.0%) | 10 → 9 |
| Fields · Adapters · 1 · Claude Code | 4 | 32 → 32 | 65,947 → 39,693 (-39.8%) | 15.30 → 15.87 (+3.7%) | 15 → 8 |
| Fields · Adapters · 2 · Codex | 4 | 32 → 32 | 8,577 → 6,349 (-26.0%) | 18.60 → 17.69 (-4.9%) | 10 → 6 |
| Fields · Adapters · 2 · Claude Code | 4 | 32 → 32 | 60,306 → 25,568 (-57.6%) | 15.17 → 8.45 (-44.3%) | 15 → 5 |
| Fields · Integrations · 1 · Codex | 4 | 32 → 32 | 7,323 → 10,050 (+37.2%) | 16.89 → 18.07 (+6.9%) | 10 → 8 |
| Fields · Integrations · 1 · Claude Code | 4 | 32 → 32 | 75,836 → 38,147 (-49.7%) | 19.77 → 11.98 (-39.4%) | 16 → 5 |
| Fields · Integrations · 2 · Codex | 4 | 32 → 32 | 9,093 → 6,040 (-33.6%) | 16.34 → 14.97 (-8.4%) | 10 → 4 |
| Fields · Integrations · 2 · Claude Code | 4 | 32 → 32 | 83,104 → 21,123 (-74.6%) | 20.51 → 11.29 (-45.0%) | 18 → 3 |
| Fields · Operations · 1 · Codex | 4 | 32 → 32 | 5,430 → 9,098 (+67.5%) | 22.95 → 18.73 (-18.4%) | 14 → 7 |
| Fields · Operations · 1 · Claude Code | 4 | 32 → 32 | 75,410 → 33,640 (-55.4%) | 19.76 → 12.12 (-38.7%) | 16 → 7 |
| Fields · Operations · 2 · Codex | 4 | 32 → 32 | 11,132 → 8,306 (-25.4%) | 23.40 → 16.57 (-29.2%) | 16 → 6 |
| Fields · Operations · 2 · Claude Code | 4 | 32 → 32 | 83,516 → 32,845 (-60.7%) | 18.92 → 10.65 (-43.7%) | 18 → 5 |
| Fields · Interfaces · 1 · Codex | 4 | 32 → 32 | 9,343 → 5,640 (-39.6%) | 21.44 → 17.91 (-16.5%) | 14 → 6 |
| Fields · Interfaces · 1 · Claude Code | 4 | 32 → 32 | 78,146 → 29,440 (-62.3%) | 20.97 → 11.43 (-45.5%) | 21 → 6 |
| Fields · Interfaces · 2 · Codex | 4 | 32 → 32 | 6,932 → 6,208 (-10.4%) | 18.61 → 18.83 (+1.2%) | 13 → 7 |
| Fields · Interfaces · 2 · Claude Code | 4 | 32 → 32 | 70,550 → 33,764 (-52.1%) | 19.93 → 14.19 (-28.8%) | 19 → 9 |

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
- Fields · Transfer · round 2 · Claude Code · web · files scored 0/8. The JSON after a preface matched all eight fields.
- Fields · Transfer · round 2 · Claude Code · web · cancel scored 0/8. The JSON after a preface matched all eight fields.
