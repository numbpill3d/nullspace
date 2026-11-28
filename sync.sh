#!/bin/sh
# Copy the live NULLSPACE files from $HOME into this repo (backups excluded).
set -e
cd "$(dirname "$0")"; mkdir -p home/.config; cd home
H="$HOME"
X="--exclude=*bak* --exclude=*-bak --exclude=__pycache__"
rsync -a --delete $X "$H/.config/nullspace/" .config/nullspace/
mkdir -p .config/sway .local/bin
cp "$H/.config/sway/config" .config/sway/config
for f in nullspace-session ns-bar ns-drop ns-glyphs ns-lock ns-power ns-shot ns-welcome; do
  cp "$H/.local/bin/$f" .local/bin/
done
cp "$H/nullspace-setup.sh" ./nullspace-setup.sh
mkdir -p ../system && cp /usr/share/wayland-sessions/nullspace.desktop ../system/
echo "synced → $(pwd)"
