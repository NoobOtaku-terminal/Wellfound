#!/usr/bin/env bash
set -euo pipefail

# Downloads AMFI NAVAll.txt (follows redirects) and writes a two-column TSV
# containing Scheme Name and Net Asset Value to nav.tsv in this folder.

URL="https://portal.amfiindia.com/spages/NAVAll.txt"
OUTDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUTFILE="$OUTDIR/nav.tsv"

# Fetch, strip carriage returns, rebuild wrapped lines, extract Scheme Name and NAV
curl -sL "$URL" | \
tr -d '\r' | \
awk '
  BEGIN { buf = "" }
  {
    # Accumulate lines - many records are wrapped
    if (buf == "") buf = $0; else buf = buf $0
    
    # Check if we have a complete record ending with date pattern
    if (buf ~ /[0-9]{2}-[A-Z][a-z]{2}-[0-9]{4}$/) {
      # Skip header and blank lines
      if (buf ~ /^Scheme Code;/ || buf ~ /^[ ]*$/) {
        buf = ""
        next
      }
      
      # Split by semicolon
      n = split(buf, a, ";")
      if (n >= 5) {
        name = a[4]
        val  = a[5]
        # Clean up whitespace
        gsub(/^[ \t]+|[ \t]+$/, "", name)
        gsub(/^[ \t]+|[ \t]+$/, "", val)
        print name "\t" val
      }
      buf = ""
    }
  }
' > "$OUTFILE"

echo "Wrote TSV to: $OUTFILE"
#!/bin/bash

# Fetch data from AMFI portal and extract Scheme Name and Net Asset Value
curl -s https://portal.amfiindia.com/spages/NAVAll.txt | \
awk -F';' 'NR==1 || (NF>=5 && $4!="" && $5!="") {print $4"\t"$5}' > nav_data.tsv
