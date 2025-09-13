#!/bin/bash

URL="https://www.amfiindia.com/spages/NAVAll.txt"
OUTPUT="amfi_nav.tsv"

# Fetch file
curl -s "$URL" | \
# Skip headers till the data part starts (look for "Scheme Code;ISIN Div Payout/ISIN Growth;ISIN Div Reinvestment;Scheme Name;Net Asset Value;Date")
awk -F ';' 'NR>1 && NF>=5 {print $4 "\t" $5}' > "$OUTPUT"

echo "✅ Extracted Scheme Name and Asset Value into $OUTPUT"
