#!/bin/sh
# Put every file under home/ into $HOME.
#   - as the original user (/home/scorn): symlinks, so the repo IS the live config
#   - anyone else: copies, with /home/scorn rewritten to your $HOME
# Existing files are moved aside to <file>.pre-repo-bak first.
set -e
REPO="$(cd "$(dirname "$0")" && pwd)"
cd "$REPO/home"
find . -type f | while read -r f; do
  rel="${f#./}"; dst="$HOME/$rel"
  mkdir -p "$(dirname "$dst")"
  if [ -e "$dst" ] && [ ! -L "$dst" ]; then mv "$dst" "$dst.pre-repo-bak"; fi
  if [ "$HOME" = /home/scorn ]; then
    ln -sfn "$REPO/home/$rel" "$dst"
  else
    rm -f "$dst"; cp "$rel" "$dst"
    case "$rel" in *.png|*.json|*.min.js) ;; *) sed -i "s|/home/scorn|$HOME|g" "$dst";; esac
  fi
  echo "  $rel"
done
[ -d "$REPO/system" ] && echo "system files (need sudo): sudo cp $REPO/system/* /usr/share/wayland-sessions/"
echo done.
