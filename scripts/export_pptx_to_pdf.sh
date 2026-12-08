#!/usr/bin/env bash
# Batch re-export all updated .pptx slide decks to .pdf using Microsoft PowerPoint on macOS
set -euo pipefail
REPO_ROOT="${1:-$(cd "$(dirname "$0")/.." && pwd)}"

osascript - "$REPO_ROOT" <<'APPLESCRIPT'
on run argv
  set repoRoot to item 1 of argv
  set pptxFiles to paragraphs of (do shell script "find " & quoted form of repoRoot & " -name '*.pptx' | sort")
  tell application "Microsoft PowerPoint" to activate
  repeat with f in pptxFiles
    set fStr to contents of f
    if length of fStr > 0 then
      set pdfStr to (text 1 thru -6 of fStr) & ".pdf"
      set inFile to (fStr as POSIX file)
      set outFile to (pdfStr as POSIX file)
      tell application "Microsoft PowerPoint"
        open inFile
        save active presentation in outFile as save as PDF
        close active presentation saving no
      end tell
    end if
  end repeat
end run
APPLESCRIPT
echo "Exported all .pptx files in $REPO_ROOT to .pdf!"
