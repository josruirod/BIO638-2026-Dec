#!/usr/bin/env bash
# Batch re-export all updated .pptx slide decks to .pdf using Microsoft PowerPoint on macOS
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

osascript - "$REPO_ROOT" <<'APPLESCRIPT'
on run argv
  set repoRoot to item 1 of argv
  tell application "Microsoft PowerPoint"
    activate
    set pptxFiles to paragraphs of (do shell script "find " & quoted form of repoRoot & " -name '*.pptx' | sort")
    repeat with f in pptxFiles
      if length of f > 0 then
        set pdfPath to (text 1 thru -6 of f) & ".pdf"
        set posixFile to POSIX file f
        open posixFile
        save active presentation in (POSIX file pdfPath) as save as PDF
        close active presentation saving no
      end if
    end repeat
  end tell
end run
APPLESCRIPT
echo "Exported all .pptx files in $REPO_ROOT to .pdf!"
