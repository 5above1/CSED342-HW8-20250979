#!/usr/bin/env bash
# Build report/final_report.pdf from the HTML parts with headless Edge.
cd "$(dirname "$0")"
cat head.html part1.html part2.html part3.html refs.html > final_report.html
echo "</body></html>" >> final_report.html
rm -f final_report.pdf
"/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --disable-gpu --no-pdf-header-footer \
  --user-data-dir="$(cygpath -w "$TEMP/edgepdf")" \
  --print-to-pdf="$(cygpath -w "$PWD/final_report.pdf")" "file:///$(cygpath -m "$PWD/final_report.html")" 2>/dev/null
for i in 1 2 3 4 5 6 7 8 9 10; do [ -s final_report.pdf ] && break; sleep 1; done
ls -la final_report.pdf
