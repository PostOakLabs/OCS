#!/usr/bin/env bash
# build_pdf.sh: render NOTE.md to NOTE.pdf (pandoc -> AASTeX 7.0.1 -> xelatex).
# NOTE.md is the source of record and is not modified. Needs pandoc >= 3 and a
# TeX install with aastex701 (MiKTeX on the build host). Also prints the
# Sec. 12 word count of NOTE-SOURCES.md (AAS reading: table body rows excluded).
set -euo pipefail
cd "$(dirname "$0")"
# \date = date of the last commit that touched NOTE.md (draft-date policy).
NOTE_DATE=$(date -d "$(git log -1 --format=%cs -- NOTE.md)" '+%Y %B %-d')
pandoc NOTE.md -V date="$NOTE_DATE" --from markdown-implicit_figures --lua-filter note-filter.lua \
  --template note-template.tex --pdf-engine=xelatex -o NOTE.pdf
python - <<'PY'
import re
lines = open('NOTE.md', encoding='utf-8').read().splitlines()
strip = lambda s: re.sub(r'[#*`|>_\-]', ' ', s)
raw = sum(len(l.split()) for l in lines)
clean = [strip(l) for l in lines]
syn = sum(len(l.split()) for l in clean)
rows = [i for i, l in enumerate(lines) if re.match(r'^\| [BHK] \|', l)]
aas = sum(len(l.split()) for i, l in enumerate(clean) if i not in rows)
print(f'raw {raw}  syntax-removed {syn}  AAS reading (table rows excluded, {len(rows)} rows) {aas}')
PY
