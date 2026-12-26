# Documentation benchmark rounds

[Summary tables](RESULTS.md) · [Method](README.md) · [Session counters](measurements.json)

Newest builds first. Read web only → web plus MirrorArc. Each reply has eight checks. Tokens include output and reported helpers, excluding cache reads. Time includes launch and all tool calls. The last column counts target terms in excerpts from the expected pages in the first package. A dash means no package was returned.

## Tables · Integrations · Round 2

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Webhook receiver mapping · Codex | 8 → 8 | 3 → 3 | 10,599 → 7,881 | 17.715 → 23.296 | 4/8 |
| Webhook receiver mapping · Claude Code | 8 → 8 | 6 → 3 | 103,303 → 57,411 | 32.318 → 14.702 | 4/8 |
| Lifecycle event routing · Codex | 8 → 8 | 2 → 2 | 7,594 → 8,341 | 16.988 → 20.991 | 5/8 |
| Lifecycle event routing · Claude Code | 8 → 8 | 4 → 1 | 118,318 → 45,672 | 20.968 → 14.173 | 7/8 |
| Remote MCP configuration · Codex | 8 → 8 | 3 → 2 | 11,019 → 4,259 | 19.394 → 17.827 | 4/8 |
| Remote MCP configuration · Claude Code | 8 → 8 | 6 → 3 | 73,941 → 11,869 | 22.138 → 10.401 | 4/8 |
| Deferred tool discovery · Codex | 8 → 8 | 2 → 1 | 10,715 → 8,103 | 13.618 → 17.078 | 6/8 |
| Deferred tool discovery · Claude Code | 8 → 8 | 2 → 2 | 37,520 → 38,065 | 11.729 → 12.397 | 4/8 |

## Tables · Integrations · Round 1

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Webhook receiver mapping · Codex | 8 → 8 | 3 → 3 | 11,004 → 8,032 | 17.084 → 22.547 | 4/8 |
| Webhook receiver mapping · Claude Code | 8 → 8 | 4 → 4 | 66,823 → 56,942 | 16.975 → 23.775 | 4/8 |
| Lifecycle event routing · Codex | 8 → 8 | 4 → 2 | 8,719 → 8,112 | 21.238 → 16.517 | 6/8 |
| Lifecycle event routing · Claude Code | 8 → 8 | 3 → 1 | 100,569 → 45,248 | 19.192 → 11.887 | 6/8 |
| Remote MCP configuration · Codex | 8 → 8 | 3 → 1 | 8,085 → 4,438 | 20.908 → 15.198 | 8/8 |
| Remote MCP configuration · Claude Code | 8 → 8 | 6 → 3 | 69,016 → 12,622 | 20.136 → 11.297 | 8/8 |
| Deferred tool discovery · Codex | 8 → 8 | 2 → 2 | 3,836 → 5,125 | 16.270 → 18.565 | 7/8 |
| Deferred tool discovery · Claude Code | 8 → 8 | 2 → 1 | 35,431 → 23,841 | 7.212 → 12.562 | 8/8 |

## Tables · Adapters · Round 2

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Vision request adapters · Codex | 8 → 8 | 4 → 1 | 7,283 → 8,817 | 20.152 → 14.095 | 7/8 |
| Vision request adapters · Claude Code | 8 → 8 | 3 → 3 | 27,270 → 28,185 | 12.618 → 14.549 | 0/8 |
| Structured response validation · Codex | 8 → 8 | 3 → 0 | 7,004 → 7,732 | 19.930 → 11.375 | 8/8 |
| Structured response validation · Claude Code | 8 → 8 | 2 → 0 | 55,764 → 8,159 | 9.604 → 5.676 | 4/8 |
| Web search citation parser · Codex | 8 → 8 | 3 → 0 | 5,567 → 18,033 | 23.045 → 12.634 | 8/8 |
| Web search citation parser · Claude Code | 8 → 8 | 2 → 1 | 39,649 → 21,987 | 8.502 → 8.169 | 8/8 |
| Rate limit response headers · Codex | 8 → 8 | 1 → 2 | 3,759 → 4,166 | 16.305 → 17.422 | 8/8 |
| Rate limit response headers · Claude Code | 8 → 8 | 2 → 0 | 31,241 → 8,219 | 9.138 → 5.883 | 8/8 |

## Tables · Adapters · Round 1

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Vision request adapters · Codex | 8 → 8 | 3 → 2 | 11,388 → 4,143 | 19.329 → 19.890 | 7/8 |
| Vision request adapters · Claude Code | 8 → 8 | 3 → 4 | 26,912 → 47,537 | 10.784 → 18.389 | 0/8 |
| Structured response validation · Codex | 8 → 8 | 3 → 0 | 7,306 → 17,875 | 18.427 → 10.702 | 8/8 |
| Structured response validation · Claude Code | 8 → 8 | 2 → 0 | 55,935 → 8,071 | 9.428 → 4.954 | 4/8 |
| Web search citation parser · Codex | 8 → 8 | 2 → 0 | 7,789 → 7,607 | 15.802 → 12.793 | 8/8 |
| Web search citation parser · Claude Code | 8 → 8 | 4 → 1 | 73,245 → 21,977 | 14.420 → 7.788 | 4/8 |
| Rate limit response headers · Codex | 8 → 8 | 2 → 0 | 7,834 → 3,514 | 15.729 → 11.313 | 8/8 |
| Rate limit response headers · Claude Code | 8 → 8 | 2 → 0 | 30,255 → 8,202 | 7.412 → 5.616 | 8/8 |

## Tables · Transfer · Round 2

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Streaming event handling · Codex | 8 → 8 | 4 → 0 | 8,540 → 3,518 | 22.605 → 10.283 | 8/8 |
| Streaming event handling · Claude Code | 8 → 8 | 6 → 0 | 105,185 → 8,048 | 25.714 → 5.195 | 8/8 |
| PDF input adapters · Codex | 8 → 8 | 3 → 0 | 7,348 → 7,552 | 18.510 → 12.180 | 8/8 |
| PDF input adapters · Claude Code | 0 → 8 | 7 → 0 | 69,723 → 8,403 | 23.500 → 5.214 | 8/8 |
| API error routing · Codex | 8 → 8 | 4 → 0 | 11,541 → 4,732 | 20.980 → 11.380 | 8/8 |
| API error routing · Claude Code | 0 → 8 | 7 → 0 | 43,032 → 8,451 | 19.940 → 6.032 | 8/8 |
| Interrupted batch recovery · Codex | 8 → 8 | 3 → 1 | 11,909 → 9,472 | 18.349 → 16.408 | 8/8 |
| Interrupted batch recovery · Claude Code | 8 → 8 | 6 → 2 | 77,889 → 24,069 | 22.812 → 10.275 | 8/8 |

## Tables · Transfer · Round 1

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Streaming event handling · Codex | 8 → 8 | 2 → 0 | 6,757 → 3,435 | 16.365 → 11.317 | 8/8 |
| Streaming event handling · Claude Code | 8 → 8 | 6 → 0 | 101,544 → 8,078 | 27.872 → 5.651 | 8/8 |
| PDF input adapters · Codex | 8 → 8 | 2 → 0 | 6,894 → 17,774 | 16.248 → 12.284 | 8/8 |
| PDF input adapters · Claude Code | 0 → 8 | 7 → 0 | 59,823 → 8,392 | 23.623 → 5.276 | 8/8 |
| API error routing · Codex | 8 → 8 | 3 → 0 | 21,857 → 3,471 | 23.892 → 13.107 | 8/8 |
| API error routing · Claude Code | 8 → 8 | 5 → 0 | 58,897 → 8,446 | 20.510 → 5.679 | 8/8 |
| Interrupted batch recovery · Codex | 8 → 8 | 5 → 1 | 6,942 → 4,756 | 22.024 → 14.209 | 8/8 |
| Interrupted batch recovery · Claude Code | 8 → 8 | 7 → 2 | 72,769 → 24,007 | 26.446 → 9.723 | 8/8 |

## Tables · Original · Round 2

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 8 → 8 | 4 → 0 | 11,688 → 7,465 | 20.287 → 10.849 | 6/6 |
| Out-of-order tool calls · Claude Code | 8 → 8 | 2 → 0 | 45,371 → 8,095 | 9.319 → 5.304 | 6/6 |
| Nightly batch sizing · Codex | 8 → 8 | 2 → 0 | 6,699 → 7,581 | 14.147 → 11.185 | 6/6 |
| Nightly batch sizing · Claude Code | 8 → 8 | 4 → 0 | 52,793 → 8,112 | 17.412 → 5.247 | 6/6 |
| Repository instructions · Codex | 8 → 8 | 3 → 0 | 4,541 → 7,610 | 20.968 → 12.204 | 8/8 |
| Repository instructions · Claude Code | 8 → 8 | 7 → 0 | 69,194 → 8,265 | 25.791 → 6.768 | 8/8 |
| Prompt cache telemetry · Codex | 8 → 8 | 4 → 1 | 12,101 → 10,816 | 22.912 → 20.452 | 7/8 |
| Prompt cache telemetry · Claude Code | 8 → 8 | 3 → 1 | 89,075 → 31,875 | 22.788 → 12.814 | 6/8 |

## Tables · Original · Round 1

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 8 → 8 | 4 → 0 | 11,467 → 3,548 | 21.526 → 13.180 | 6/6 |
| Out-of-order tool calls · Claude Code | 8 → 8 | 2 → 0 | 45,172 → 7,832 | 8.789 → 5.071 | 6/6 |
| Nightly batch sizing · Codex | 8 → 8 | 2 → 2 | 6,733 → 19,598 | 15.729 → 20.372 | 6/6 |
| Nightly batch sizing · Claude Code | 8 → 8 | 4 → 0 | 53,534 → 8,157 | 16.395 → 5.466 | 6/6 |
| Repository instructions · Codex | 8 → 8 | 3 → 1 | 11,347 → 4,322 | 20.088 → 16.029 | 8/8 |
| Repository instructions · Claude Code | 8 → 8 | 8 → 0 | 78,270 → 8,373 | 20.656 → 6.277 | 8/8 |
| Prompt cache telemetry · Codex | 8 → 8 | 5 → 2 | 6,551 → 12,183 | 28.167 → 18.187 | 8/8 |
| Prompt cache telemetry · Claude Code | 8 → 8 | 4 → 2 | 104,762 → 71,358 | 18.375 → 14.580 | 5/8 |

## Coverage · Adapters · Round 2

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Vision request adapters · Codex | 8 → 8 | 3 → 2 | 11,457 → 4,474 | 19.175 → 17.644 | 7/8 |
| Vision request adapters · Claude Code | 8 → 8 | 4 → 4 | 58,123 → 50,639 | 17.565 → 19.138 | 7/8 |
| Structured response validation · Codex | 8 → 8 | 4 → 0 | 13,660 → 3,565 | 22.233 → 10.504 | 8/8 |
| Structured response validation · Claude Code | 8 → 8 | 2 → 1 | 55,651 → 45,743 | 8.714 → 12.606 | 0/8 |
| Web search citation parser · Codex | 8 → 8 | 2 → 2 | 10,704 → 5,449 | 15.729 → 19.849 | 8/8 |
| Web search citation parser · Claude Code | 8 → 8 | 4 → 1 | 83,955 → 21,909 | 17.892 → 6.947 | 8/8 |
| Rate limit response headers · Codex | 8 → 8 | 2 → 1 | 6,748 → 3,530 | 19.229 → 16.257 | 0/8 |
| Rate limit response headers · Claude Code | 8 → 8 | 2 → 2 | 30,992 → 32,774 | 9.281 → 13.954 | 3/8 |

## Coverage · Adapters · Round 1

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Vision request adapters · Codex | 8 → 8 | 2 → 1 | 10,903 → 5,391 | 15.222 → 17.800 | 7/8 |
| Vision request adapters · Claude Code | 8 → 8 | 4 → 4 | 70,577 → 47,646 | 19.114 → 17.648 | 0/8 |
| Structured response validation · Codex | 8 → 8 | 3 → 0 | 10,907 → 3,549 | 19.080 → 12.116 | 4/8 |
| Structured response validation · Claude Code | 8 → 8 | 2 → 1 | 55,730 → 45,234 | 9.025 → 12.382 | 0/8 |
| Web search citation parser · Codex | 8 → 8 | 2 → 1 | 10,753 → 7,891 | 15.257 → 15.931 | 2/8 |
| Web search citation parser · Claude Code | 8 → 8 | 2 → 1 | 39,776 → 21,915 | 9.649 → 7.015 | 8/8 |
| Rate limit response headers · Codex | 8 → 8 | 2 → 2 | 7,903 → 4,320 | 15.894 → 19.205 | 0/8 |
| Rate limit response headers · Claude Code | 8 → 8 | 2 → 2 | 30,133 → 33,829 | 7.120 → 15.925 | 3/8 |

## Coverage · Transfer · Round 2

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Streaming event handling · Codex | 8 → 8 | 3 → 0 | 11,111 → 3,574 | 17.527 → 15.512 | 8/8 |
| Streaming event handling · Claude Code | 8 → 8 | 6 → 1 | 80,247 → 41,211 | 20.082 → 12.785 | 7/8 |
| PDF input adapters · Codex | 8 → 8 | 4 → 1 | 11,369 → 7,894 | 20.448 → 15.710 | 8/8 |
| PDF input adapters · Claude Code | 0 → 0 | 7 → 5 | 68,788 → 27,568 | 23.903 → 18.742 | 5/8 |
| API error routing · Codex | 8 → 8 | 3 → 0 | 10,972 → 3,733 | 19.511 → 12.980 | 8/8 |
| API error routing · Claude Code | 8 → 8 | 7 → 0 | 71,982 → 8,495 | 30.089 → 6.046 | 8/8 |
| Interrupted batch recovery · Codex | 8 → 8 | 4 → 3 | 19,850 → 8,462 | 24.920 → 21.206 | 4/8 |
| Interrupted batch recovery · Claude Code | 8 → 8 | 7 → 3 | 72,885 → 25,379 | 26.128 → 11.572 | 8/8 |

## Coverage · Transfer · Round 1

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Streaming event handling · Codex | 8 → 8 | 3 → 0 | 7,107 → 17,814 | 21.746 → 12.296 | 8/8 |
| Streaming event handling · Claude Code | 8 → 8 | 7 → 0 | 89,594 → 8,196 | 26.275 → 6.243 | 8/8 |
| PDF input adapters · Codex | 8 → 8 | 3 → 1 | 8,086 → 18,396 | 21.269 → 15.539 | 8/8 |
| PDF input adapters · Claude Code | 0 → 8 | 7 → 1 | 59,593 → 22,507 | 24.220 → 12.042 | 8/8 |
| API error routing · Codex | 8 → 8 | 3 → 1 | 11,589 → 4,362 | 21.921 → 18.335 | 7/8 |
| API error routing · Claude Code | 8 → 8 | 6 → 0 | 50,477 → 8,448 | 15.945 → 5.507 | 8/8 |
| Interrupted batch recovery · Codex | 8 → 8 | 4 → 1 | 6,576 → 19,606 | 24.645 → 15.202 | 7/8 |
| Interrupted batch recovery · Claude Code | 8 → 8 | 7 → 4 | 72,158 → 37,537 | 25.075 → 16.120 | 0/8 |

## Coverage · Original · Round 2

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 8 → 8 | 4 → 0 | 11,531 → 3,634 | 28.164 → 11.392 | 6/6 |
| Out-of-order tool calls · Claude Code | 8 → 8 | 4 → 0 | 80,014 → 7,692 | 21.020 → 5.218 | 6/6 |
| Nightly batch sizing · Codex | 8 → 8 | 2 → 0 | 7,756 → 7,497 | 15.781 → 11.999 | 6/6 |
| Nightly batch sizing · Claude Code | 8 → 8 | 4 → 0 | 27,163 → 8,089 | 11.586 → 5.347 | 6/6 |
| Repository instructions · Codex | 8 → 8 | 3 → 3 | 8,521 → 18,915 | 19.862 → 20.273 | 8/8 |
| Repository instructions · Claude Code | 8 → 8 | 6 → 0 | 83,537 → 8,505 | 19.004 → 5.900 | 8/8 |
| Prompt cache telemetry · Codex | 8 → 8 | 4 → 2 | 7,377 → 12,096 | 23.064 → 17.831 | 8/8 |
| Prompt cache telemetry · Claude Code | 8 → 8 | 4 → 2 | 119,561 → 71,622 | 56.288 → 15.011 | 8/8 |

## Coverage · Original · Round 1

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 8 → 8 | 4 → 0 | 11,490 → 3,488 | 22.593 → 13.432 | 6/6 |
| Out-of-order tool calls · Claude Code | 8 → 8 | 2 → 0 | 45,523 → 8,028 | 10.496 → 5.707 | 6/6 |
| Nightly batch sizing · Codex | 8 → 8 | 1 → 0 | 8,721 → 3,544 | 13.537 → 11.707 | 6/6 |
| Nightly batch sizing · Claude Code | 8 → 8 | 4 → 0 | 58,706 → 8,025 | 18.901 → 5.458 | 6/6 |
| Repository instructions · Codex | 8 → 8 | 3 → 2 | 7,343 → 5,564 | 21.001 → 18.380 | 8/8 |
| Repository instructions · Claude Code | 8 → 8 | 7 → 0 | 95,585 → 8,410 | 25.364 → 6.593 | 8/8 |
| Prompt cache telemetry · Codex | 8 → 8 | 5 → 2 | 12,314 → 12,170 | 24.799 → 19.766 | 8/8 |
| Prompt cache telemetry · Claude Code | 8 → 8 | 4 → 1 | 106,520 → 33,198 | 25.660 → 16.405 | 8/8 |

## Compact · Transfer · Round 2

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Streaming event handling · Codex | 8 → 8 | 3 → 4 | 8,119 → 14,412 | 21.458 → 30.025 | 2/8 |
| Streaming event handling · Claude Code | 8 → 8 | 5 → 6 | 91,739 → 99,694 | 21.984 → 22.305 | 2/8 |
| PDF input adapters · Codex | 8 → 8 | 3 → 3 | 8,349 → 5,948 | 26.724 → 24.112 | 4/8 |
| PDF input adapters · Claude Code | 8 → 0 | 5 → 5 | 52,635 → 27,483 | 19.279 → 18.423 | 0/8 |
| API error routing · Codex | 8 → 8 | 3 → 3 | 11,526 → 12,039 | 19.125 → 24.483 | 2/8 |
| API error routing · Claude Code | 8 → 8 | 4 → 6 | 58,568 → 28,366 | 21.331 → 19.792 | 2/8 |
| Interrupted batch recovery · Codex | 8 → 8 | 3 → 2 | 11,521 → 11,235 | 21.198 → 20.900 | 2/8 |
| Interrupted batch recovery · Claude Code | 8 → 0 | 6 → 4 | 70,941 → 26,717 | 20.854 → 13.511 | 8/8 |

## Compact · Transfer · Round 1

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Streaming event handling · Codex | 8 → 8 | 3 → 2 | 11,171 → 7,631 | 20.813 → 20.590 | 2/8 |
| Streaming event handling · Claude Code | 8 → 8 | 6 → 4 | 140,711 → 35,226 | 28.263 → 14.338 | 2/8 |
| PDF input adapters · Codex | 8 → 8 | 3 → 2 | 14,062 → 11,594 | 18.661 → 19.996 | 4/8 |
| PDF input adapters · Claude Code | 8 → 8 | 8 → 1 | 61,675 → 22,073 | 25.096 → 13.140 | 4/8 |
| API error routing · Codex | 8 → 8 | 3 → 3 | 11,575 → 12,091 | 30.634 → 23.055 | 2/8 |
| API error routing · Claude Code | 8 → 8 | 6 → 6 | 44,336 → 47,974 | 26.260 → 21.969 | 2/8 |
| Interrupted batch recovery · Codex | 8 → 8 | 3 → 4 | 11,772 → 14,783 | 29.632 → 24.667 | 2/8 |
| Interrupted batch recovery · Claude Code | 8 → 8 | 6 → 4 | 72,036 → 37,419 | 23.965 → 15.794 | 4/8 |

## Compact · Original · Round 2

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 8 → 8 | 4 → 0 | 7,579 → 12,581 | 22.936 → 11.554 | 6/6 |
| Out-of-order tool calls · Claude Code | 8 → 8 | 2 → 0 | 45,006 → 7,708 | 8.852 → 5.319 | 6/6 |
| Nightly batch sizing · Codex | 8 → 8 | 2 → 0 | 10,796 → 7,507 | 17.295 → 11.017 | 6/6 |
| Nightly batch sizing · Claude Code | 8 → 8 | 4 → 0 | 55,752 → 8,111 | 16.592 → 5.788 | 6/6 |
| Repository instructions · Codex | 8 → 8 | 3 → 2 | 11,282 → 8,431 | 20.439 → 20.961 | 8/8 |
| Repository instructions · Claude Code | 8 → 8 | 6 → 2 | 66,154 → 32,562 | 19.748 → 16.504 | 7/8 |
| Prompt cache telemetry · Codex | 8 → 8 | 5 → 2 | 8,045 → 9,887 | 31.391 → 22.259 | 7/8 |
| Prompt cache telemetry · Claude Code | 8 → 8 | 4 → 1 | 114,366 → 33,988 | 41.354 → 20.845 | 8/8 |

## Compact · Original · Round 1

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 8 → 8 | 4 → 0 | 7,595 → 4,632 | 23.243 → 11.400 | 6/6 |
| Out-of-order tool calls · Claude Code | 8 → 8 | 4 → 0 | 78,113 → 7,634 | 18.885 → 5.568 | 6/6 |
| Nightly batch sizing · Codex | 8 → 8 | 3 → 1 | 8,245 → 4,044 | 21.492 → 15.882 | 6/6 |
| Nightly batch sizing · Claude Code | 8 → 8 | 5 → 0 | 53,710 → 8,133 | 18.382 → 5.451 | 6/6 |
| Repository instructions · Codex | 8 → 8 | 3 → 2 | 8,818 → 8,449 | 20.290 → 19.866 | 8/8 |
| Repository instructions · Claude Code | 8 → 8 | 6 → 2 | 67,220 → 34,241 | 21.126 → 17.648 | 7/8 |
| Prompt cache telemetry · Codex | 8 → 8 | 7 → 2 | 7,723 → 6,590 | 27.623 → 23.819 | 8/8 |
| Prompt cache telemetry · Claude Code | 8 → 8 | 2 → 2 | 68,649 → 72,064 | 10.126 → 16.010 | 8/8 |

## Refined · Original · Round 2

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 8 → 8 | 3 → 0 | 11,294 → 8,667 | 21.722 → 12.362 | 6/6 |
| Out-of-order tool calls · Claude Code | 8 → 8 | 2 → 0 | 44,876 → 9,023 | 7.697 → 5.937 | 6/6 |
| Nightly batch sizing · Codex | 8 → 8 | 3 → 1 | 8,482 → 9,235 | 19.440 → 16.183 | 6/6 |
| Nightly batch sizing · Claude Code | 8 → 8 | 4 → 0 | 51,091 → 9,660 | 12.934 → 5.585 | 6/6 |
| Repository instructions · Codex | 8 → 8 | 2 → 1 | 5,731 → 7,800 | 16.895 → 19.326 | 7/8 |
| Repository instructions · Claude Code | 8 → 8 | 6 → 0 | 65,822 → 9,905 | 18.102 → 5.299 | 8/8 |
| Prompt cache telemetry · Codex | 8 → 8 | 4 → 0 | 11,851 → 6,164 | 27.315 → 11.487 | 8/8 |
| Prompt cache telemetry · Claude Code | 8 → 8 | 5 → 1 | 133,497 → 35,707 | 41.936 → 17.305 | 8/8 |

## Refined · Original · Round 1

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 8 → 8 | 4 → 0 | 11,531 → 4,254 | 24.314 → 11.538 | 6/6 |
| Out-of-order tool calls · Claude Code | 8 → 8 | 4 → 0 | 78,940 → 9,079 | 15.743 → 5.592 | 6/6 |
| Nightly batch sizing · Codex | 8 → 8 | 2 → 0 | 8,038 → 8,739 | 16.604 → 14.854 | 6/6 |
| Nightly batch sizing · Claude Code | 8 → 8 | 4 → 0 | 42,196 → 9,630 | 15.732 → 6.113 | 6/6 |
| Repository instructions · Codex | 8 → 8 | 3 → 1 | 16,523 → 5,595 | 19.386 → 13.641 | 8/8 |
| Repository instructions · Claude Code | 8 → 8 | 6 → 0 | 85,163 → 9,948 | 22.581 → 7.964 | 8/8 |
| Prompt cache telemetry · Codex | 8 → 8 | 4 → 1 | 9,747 → 10,259 | 28.118 → 16.563 | 8/8 |
| Prompt cache telemetry · Claude Code | 8 → 8 | 3 → 1 | 87,217 → 34,817 | 19.103 → 17.229 | 8/8 |

## Retrieval · Original · Round 2

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 8 → 8 | 3 → 0 | 11,263 → 8,189 | 18.872 → 12.046 | 6/6 |
| Out-of-order tool calls · Claude Code | 8 → 8 | 2 → 0 | 45,501 → 9,724 | 8.909 → 5.069 | 6/6 |
| Nightly batch sizing · Codex | 8 → 8 | 2 → 0 | 10,699 → 8,630 | 18.325 → 11.915 | 6/6 |
| Nightly batch sizing · Claude Code | 8 → 8 | 5 → 0 | 53,549 → 9,704 | 17.551 → 5.706 | 6/6 |
| Repository instructions · Codex | 8 → 8 | 3 → 1 | 5,057 → 18,267 | 23.307 → 16.188 | 6/8 |
| Repository instructions · Claude Code | 0 → 8 | 8 → 0 | 101,579 → 12,309 | 24.998 → 7.494 | 4/8 |
| Prompt cache telemetry · Codex | 8 → 8 | 3 → 1 | 9,392 → 7,717 | 27.304 → 14.985 | 7/8 |
| Prompt cache telemetry · Claude Code | 8 → 8 | 4 → 2 | 107,173 → 72,955 | 20.623 → 14.161 | 3/8 |

## Retrieval · Original · Round 1

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 8 → 8 | 3 → 0 | 16,889 → 7,475 | 22.042 → 15.661 | 6/6 |
| Out-of-order tool calls · Claude Code | 8 → 8 | 4 → 0 | 78,469 → 9,396 | 19.551 → 5.055 | 6/6 |
| Nightly batch sizing · Codex | 8 → 8 | 2 → 0 | 8,067 → 8,643 | 18.095 → 13.374 | 6/6 |
| Nightly batch sizing · Claude Code | 8 → 8 | 4 → 0 | 58,496 → 9,691 | 15.728 → 5.572 | 6/6 |
| Repository instructions · Codex | 8 → 8 | 3 → 1 | 11,257 → 9,351 | 23.811 → 14.774 | 7/8 |
| Repository instructions · Claude Code | 8 → 8 | 7 → 0 | 93,486 → 12,624 | 20.955 → 6.542 | 8/8 |
| Prompt cache telemetry · Codex | 8 → 8 | 6 → 2 | 10,725 → 11,123 | 25.693 → 20.358 | 4/8 |
| Prompt cache telemetry · Claude Code | 8 → 8 | 4 → 1 | 107,239 → 33,635 | 24.166 → 13.340 | 8/8 |

## Original · Original · Round 2

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 8 → 8 | 4 → 0 | 8,847 → 6,291 | 20.449 → 11.513 | 6/6 |
| Out-of-order tool calls · Claude Code | 8 → 8 | 2 → 0 | 45,090 → 10,502 | 8.715 → 5.108 | 6/6 |
| Nightly batch sizing · Codex | 8 → 8 | 2 → 2 | 8,507 → 10,230 | 17.400 → 21.487 | 1/6 |
| Nightly batch sizing · Claude Code | 8 → 8 | 2 → 5 | 46,710 → 28,120 | 10.959 → 19.562 | 0/6 |
| Repository instructions · Codex | 8 → 8 | 2 → 2 | 8,612 → 10,619 | 25.252 → 18.321 | 6/8 |
| Repository instructions · Claude Code | 8 → 8 | 7 → 2 | 67,967 → 27,412 | 23.109 → 9.886 | 7/8 |
| Prompt cache telemetry · Codex | 8 → 8 | 5 → 4 | 6,279 → 10,896 | 28.922 → 31.204 | 0/8 |
| Prompt cache telemetry · Claude Code | 8 → 8 | 4 → 3 | 105,934 → 106,283 | 19.583 → 55.114 | 4/8 |

## Original · Original · Round 1

| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |
|---|---:|---:|---:|---:|---:|
| Out-of-order tool calls · Codex | 8 → 8 | 3 → 0 | 11,424 → 8,360 | 22.673 → 13.072 | 6/6 |
| Out-of-order tool calls · Claude Code | 8 → 8 | 2 → 0 | 45,433 → 10,516 | 9.249 → 5.713 | 6/6 |
| Nightly batch sizing · Codex | 8 → 8 | 2 → 1 | 10,808 → 9,064 | 17.815 → 15.384 | 1/6 |
| Nightly batch sizing · Claude Code | 8 → 8 | 4 → 3 | 57,779 → 23,277 | 15.758 → 12.235 | 0/6 |
| Repository instructions · Codex | 8 → 8 | 3 → 2 | 8,542 → 10,210 | 21.785 → 23.725 | 2/8 |
| Repository instructions · Claude Code | 8 → 8 | 8 → 3 | 86,734 → 55,254 | 29.424 → 14.857 | 7/8 |
| Prompt cache telemetry · Codex | 8 → 8 | 4 → 3 | 8,365 → 11,984 | 23.779 → 26.150 | 0/8 |
| Prompt cache telemetry · Claude Code | 8 → 8 | 6 → 2 | 165,923 → 72,957 | 59.892 → 13.063 | 4/8 |
