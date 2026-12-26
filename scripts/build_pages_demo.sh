#!/usr/bin/env sh
# SPDX-License-Identifier: AGPL-3.0-or-later
set -eu

if [ "$#" -ne 1 ]; then
  echo "usage: $0 OUTPUT_DIRECTORY" >&2
  exit 2
fi

output_dir=$1
if [ -z "$output_dir" ] || [ "$output_dir" = "/" ]; then
  echo "refusing unsafe output directory: $output_dir" >&2
  exit 2
fi

repo_root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
python_bin=${PYTHON:-python3}
temp_root=$(mktemp -d)
guide_vault="$temp_root/guides"
uswds_vault="$temp_root/uswds"

cleanup() {
  rm -rf "$temp_root"
}
trap cleanup EXIT HUP INT TERM

# Register the pinned native Markdown and refresh relationships before rendering.
"$python_bin" "$repo_root/scripts/prepare_product_guides.py" "$guide_vault"
"$python_bin" "$repo_root/scripts/prepare_uswds_demo.py" "$uswds_vault"
"$python_bin" "$uswds_vault/tools/mirrorarc.py" catalog --html --include-content
for demo_vault in "$guide_vault" "$uswds_vault"; do
  "$python_bin" "$demo_vault/tools/lint_vault.py"
  "$python_bin" "$repo_root/scripts/no_data_scan.py" --paths "$demo_vault/CATALOG.html"
  grep -q '"document_content_included":true' "$demo_vault/CATALOG.html"
  grep -q 'Open workspace guide' "$demo_vault/CATALOG.html"
done

mkdir -p "$output_dir"
"$python_bin" "$repo_root/scripts/report_docs_mcp.py" --check
"$python_bin" "$repo_root/scripts/build_pages_discovery.py" \
  "$guide_vault/CATALOG.html" \
  "$output_dir" \
  --uswds-catalog "$uswds_vault/CATALOG.html" \
  --base-url "https://cz1993.github.io/MirrorArc/"

find "$output_dir" -type f -print0 | xargs -0 "$python_bin" "$repo_root/scripts/no_data_scan.py" --paths

grep -q 'data-prerendered="INDEX.md"' "$output_dir/index.html"
grep -q 'id="try-example"' "$output_dir/index.html"
grep -q 'data-prerendered="INDEX.md"' "$output_dir/uswds/index.html"
test -s "$output_dir/packs/openai-api-tools.json"
grep -q '<link rel="canonical" href="https://cz1993.github.io/MirrorArc/">' "$output_dir/index.html"
grep -q '"@type":"SoftwareSourceCode"' "$output_dir/project/index.html"
grep -q '"codeRepository":"https://github.com/cz1993/MirrorArc"' "$output_dir/project/index.html"
grep -q 'https://cz1993.github.io/MirrorArc/documents/' "$output_dir/sitemap.xml"
grep -q 'https://cz1993.github.io/MirrorArc/project/' "$output_dir/sitemap.xml"
grep -q 'id="benchmark-data"' "$output_dir/benchmarks/index.html"
grep -q '# MirrorArc' "$output_dir/llms.txt"

echo "pages demo: wrote crawlable site to $output_dir"
