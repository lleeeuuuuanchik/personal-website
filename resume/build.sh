#!/bin/sh
# Собирает PDF на всех языках в public
cd "$(dirname "$0")/.." || exit 1
for lang in ru en ka de; do
  suffix=$([ $lang = ru ] || echo "-$lang")
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --allow-file-access-from-files --no-pdf-header-footer \
    --user-data-dir="${TMPDIR:-/tmp}/resume-chrome" --print-to-pdf="public/levan-lazarov-resume$suffix.pdf" "file://$PWD/resume/resume.html?lang=$lang"
done
