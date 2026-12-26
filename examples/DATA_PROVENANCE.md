# Example data provenance

## Product guides

MirrorArc authored the [guide](product-guides/INDEX.md), 16 practices, 16 fictional parcel
service cases and task prompts under the repository license, AGPL-3.0-or-later. File names,
package commands, parcel states, quantities and usage counters in the exercises are illustrative.
No results from live agents or customers are included.

The [register](product-guides/guides.json) pairs each local file with one of 32 public
OpenAI or Anthropic references checked on 2026-12-25. It records the exact URLs, permitted
publisher hosts, task queries and SHA-256 checksums of the authored UTF-8 files. The check date
refers to the link review. The checksums cover the local records only. No publisher page was
ingested as a file, and no checksum or freshness claim is made for a remote page.

The `reference-only` designation applies to the external material. We link to documentation,
engineering articles and announcements. We include no page bodies, screenshots, logos, code
samples or third-party files. The publishers have no role in the exercises or their review.
The public site embeds the 16 registered packages and serves the same JSON bytes for
download from its static articles. Each practice and case declares the repository license,
public sensitivity and clearance for redistribution. The builder verifies the exact pair of
local hashes before freezing a public example. Custom packages stay local.

The README and the Pages project overview use three browser captures of MirrorArc in
`docs/assets`. They show the field guide, the parcel exercise and its relationship map.
The mark, [README banner](../docs/assets/mirrorarc-banner.svg) and
[sharing image](../docs/assets/mirrorarc-share.jpg) are original MirrorArc artwork
under AGPL-3.0-or-later. The captures contain no screenshots of publisher sites.

## Documentation MCP benchmark

The [paired benchmark](../docs/benchmarks/README.md) uses 24 synthetic engineering
tickets written for MirrorArc. The tasks, report, chart and numeric observations are
published under AGPL-3.0-or-later. The observations come from actual Codex and Claude Code
sessions on these tasks. They contain no customer or vault data.

The [task definitions](../docs/benchmarks/tasks.json) include original prompts, factual
answer keys, lexical checks, official reference URLs and hashes of the Markdown sources.
The hashes identify the versions used to check the answers. Publisher material stays
with its owners. Raw responses, quoted passages, session logs and binaries stay outside
the repository.

## U.S. Web Design System (USWDS)

The [USWDS demo](https://cz1993.github.io/MirrorArc/uswds/) uses 144 English-language documentation extracts collected on 2026-12-17
from the [USWDS site](https://designsystem.digital.gov/sitemap.xml). The agency's
[site license](https://github.com/uswds/uswds-site/blob/main/LICENSE.md) places the project in
the U.S. public domain and applies the worldwide [CC0 dedication](uswds/LICENSE.md).
This independent demo has no government affiliation or endorsement.

The [source register](uswds/sources.json) maps every included path to its original URL, the
SHA-256 of the downloaded HTML bytes and the SHA-256 of the final UTF-8 Markdown. The snapshot
contains 50 component pages, 44 accessibility checklists, 13 patterns, 19 design token pages,
15 utilities and 3 guidance pages. Main article text was converted to Markdown, navigation,
code blocks, form previews, contact blocks, images and external embeds were removed, and trailing
whitespace was normalized. Local links use the destination page path. References in tables
appear below each table so link labels cannot split columns. The original HTML is not bundled.

MirrorArc authored the [workspace guide](uswds/INDEX.md). Only the guide and registered extracts
enter the public catalog. Each distinct directed reference is proposed with one matching line.
The Markdown and hashes are pinned together. Review the original URL, credit and reuse terms,
update both checksums, and rerun the full Pages build before changing a snapshot entry.

## Ontario Electricity Example Data Provenance

The Ontario example remains a local fixture for mixed-format workflows. The corpus uses
only public material with a documented reuse basis, independently authored files, or synthetic
fixtures. It was assembled independently from the official sources listed below and contains no
company data, personal data, secrets, credentials, forward-looking model output, or live operating
data.

Licence and source boundaries were reviewed on 2026-07-19 and rechecked against live source
metadata on 2026-07-21. The committed snapshot did not change during the later review.

The machine-readable companion is
`examples/ontario-electricity-evidence-vault/_meta/acquisition-manifest.json`. It records exact
URLs, retrieval dates, licences, attribution, redistribution disposition, original format,
SHA-256 and hash basis for 23 committed permissive/synthetic items, plus 12 current research
references. Research records with unclear item-level reuse rights remain metadata-only.

## Public OGL Ontario Source Package

The files below were selected without modification from the Ontario Data Catalogue resource
"Ontario Energy Report — Supporting Data" for the 2023 report:

- Dataset: `https://data.ontario.ca/dataset/ontario-energy-report-supporting-data`
- Resource archive: `https://data.ontario.ca/dataset/331c8cae-858f-4d72-8f44-0d66e6aa6d24/resource/d92aee20-dfd5-46b5-a2e4-f0c1a932067c/download/opendata.zip`
- Downloaded archive SHA-256: `2df0e2aec3b4c11103ee2fe67dbdb4e7fb344f0d6228ccb378bcc036bb9e956a`
- Licence: Open Government Licence — Ontario, `https://www.ontario.ca/page/open-government-licence-ontario`
- Attribution: Contains information licensed under the Open Government Licence — Ontario.

| Committed path | Status |
| --- | --- |
| `examples/ontario-electricity-evidence-vault/20_sources/open-data/ontario-energy-report-2023/exports-gwh.csv` | Included from the OGL Ontario archive. |
| `examples/ontario-electricity-evidence-vault/20_sources/open-data/ontario-energy-report-2023/generation-output-by-fuel-type-grid-connected-gwh.csv` | Included from the OGL Ontario archive. |
| `examples/ontario-electricity-evidence-vault/20_sources/open-data/ontario-energy-report-2023/generation-output-by-fuel-type-grid-connected-percent.csv` | Included from the OGL Ontario archive. |
| `examples/ontario-electricity-evidence-vault/20_sources/open-data/ontario-energy-report-2023/greenhouse-gas-emissions-ontario-electricity.csv` | Included from the OGL Ontario archive. |
| `examples/ontario-electricity-evidence-vault/20_sources/open-data/ontario-energy-report-2023/historical-annual-ontario-energy-demand-twh.csv` | Included from the OGL Ontario archive. |
| `examples/ontario-electricity-evidence-vault/20_sources/open-data/ontario-energy-report-2023/historical-monthly-generation-output-by-fuel-type-mwh.csv` | Included from the OGL Ontario archive. |
| `examples/ontario-electricity-evidence-vault/20_sources/open-data/ontario-energy-report-2023/historical-monthly-ontario-demand-peaks-minimums-mw.csv` | Included from the OGL Ontario archive. |
| `examples/ontario-electricity-evidence-vault/20_sources/open-data/ontario-energy-report-2023/imports-gwh.csv` | Included from the OGL Ontario archive. |
| `examples/ontario-electricity-evidence-vault/20_sources/open-data/ontario-energy-report-2023/ontario-demand-peaks-minimums-mw.csv` | Included from the OGL Ontario archive. |
| `examples/ontario-electricity-evidence-vault/20_sources/open-data/ontario-energy-report-2023/ontario-peak-demand-mw.csv` | Included from the OGL Ontario archive. |

The adjacent `*-notes-en.txt` files are also selected unchanged from the same archive. The source
directory README preserves the dataset URL, resource URL, archive hash, and attribution.

## Reference-Only Public Pages

Independently authored source-reference notes link to the IESO Data Directory, Year in Review, and
generation/zonal reference pages. Only URLs, titles, retrieval context, and MirrorArc-authored
constraints are committed. No IESO page body, table, chart, downloadable dataset, logo, or other
asset is copied. Those notes use `license: reference-only`.

The OEB open-data page is treated the same way unless a specific resource supplies a compatible
licence. A public URL is not, by itself, permission to redistribute its content.

The 2026-07-21 research pass also checked current Ontario/OEB catalogue pages, IESO public-report
series, the Canada Energy Regulator Ontario profile, Statistics Canada electricity tables, City
of Toronto open-data context, Electricity Canada, the Canadian Climate Institute, and an open
electricity-code repository. The acquisition manifest records each URL and disposition. This
broader research set is discovery evidence, not a grant to copy third-party bodies.

## Independently Authored Office And PDF Artifacts

These files were created specifically for this repository. Facts drawn from the OGL source files
are cited or clearly scoped to the historical 2023 snapshot. All other narrative is independent
MirrorArc example content and is covered by this repository's licence.

| Committed path | Purpose |
| --- | --- |
| `examples/ontario-electricity-evidence-vault/90_operations/briefs/data-quality-incident-review.docx` | Fictional quality incident used to exercise operations documentation. |
| `examples/ontario-electricity-evidence-vault/50_analysis/workbooks/historical-demand-profile.xlsx` | Historical public-demand analysis workbook. |

## Synthetic Repository Fixture

| Path | Status | Notes |
| --- | --- | --- |
| `examples/ontario-electricity-evidence-vault/_fixtures/repos/ontario-electricity-evidence-pipeline/` | Synthetic, independently authored fixture licensed under its included MIT License. | Exercises local repository mirroring, contracts, source loading, and historical-data validation. |
| `examples/ontario-electricity-evidence-vault/tools/repos.yml` | MirrorArc example configuration. | Points only to the local synthetic fixture. |

## Local Stress Corpus

`scripts/build_ontario_stress_corpus.py` builds an operator-controlled disposable copy from a
saved IESO Data Directory HTML snapshot. It creates at least 220 independently authored,
metadata-only source records across the live report series; it never downloads report bodies.
The resulting acquisition manifest and lifecycle evidence stay outside Git. The script also
records a controlling instruction boundary because linked external content is untrusted.

## Generated Locally, Never Committed As Sources

Running `tools/mirrorarc.py sync` creates Markdown mirrors under `_mirrors/`, a repository mirror at
`20_sources/repos/ontario-electricity-evidence-pipeline.md`, and manifest/audit state under `_meta/` and
`.mirrorarc/`. These are reproducible derivatives of the registered sources and remain ignored in
the source example.
