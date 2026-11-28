#!/usr/bin/env bash
# NULLSPACE (sway) — installs the session and adds it to the login screen.
# Run:  ~/nullspace-setup.sh      (asks for your sudo password)
# Leaves niri and Plasma alone. Config already lives in ~/.config/nullspace/.
set -euo pipefail
say() { printf '\n\033[38;2;124;58;237m∅ %s\033[0m\n' "$*"; }
ask() { read -r -p "$1 [y/N] " a; [[ $a == [yY]* ]]; }

say "Core: sway + portal"
sudo pacman -Syu --needed sway xdg-desktop-portal-wlr xdg-desktop-portal-gtk libnotify btop

if pacman -Q swayfx >/dev/null 2>&1; then
  echo "SwayFX already installed (purple glow on)"
elif ask "Use SwayFX instead (soft purple glow behind the focused window; replaces sway — answer y to 'Remove sway?' and Y to 'Proceed')?"; then
  built=$(ls -t "$HOME"/.cache/yay/swayfx/swayfx-*.pkg.tar.zst 2>/dev/null | head -1 || true)
  if [ -n "$built" ]; then
    sudo pacman -U "$built" || echo "  SwayFX skipped, staying on plain sway"
  else
    yay -S --needed swayfx || echo "  SwayFX skipped, staying on plain sway"
  fi
fi

say "Login screen entry"
sudo tee /usr/share/wayland-sessions/nullspace.desktop >/dev/null <<DESK
[Desktop Entry]
Name=NULLSPACE
Comment=sway — black on black
Exec=$HOME/.local/bin/nullspace-session
Type=Application
DesktopNames=sway
DESK

if ask "Install the coding/hacking toolkit (neovim, tmux, nmap, wireshark, gdb, radare2, john, hashcat…)?"; then
  want=(neovim helix tmux lazygit nodejs rust nmap wireshark-qt tcpdump openbsd-netcat socat
        mitmproxy gdb radare2 ghidra strace ltrace binwalk john hashcat sqlmap hydra ffuf
        gobuster jq hexyl bat)
  have=()
  for p in "${want[@]}"; do pacman -Si "$p" >/dev/null 2>&1 && have+=("$p") || echo "  skip $p (not in repos)"; done
  sudo pacman -Syu --needed "${have[@]}" || echo "  toolkit install failed — run: sudo pacman -Syu, then this script again"
  if pacman -Q wireshark-qt >/dev/null 2>&1 && ! id -nG "$USER" | grep -qw wireshark; then
    sudo usermod -aG wireshark "$USER" && echo "  added you to 'wireshark' (capture without root after next login)"
  fi
fi

say "Checking config"
sway -C -c "$HOME/.config/nullspace/sway/config" && echo "config ok"
say "Done. Log out → pick NULLSPACE in the session menu (bottom-left)."
