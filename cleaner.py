import os
from dataclasses import dataclass
from typing import List

@dataclass
class CleanTask:
    id: str
    name: str
    description: str
    command: List[str]

def get_tasks() -> List[CleanTask]:
    home = os.path.expanduser("~")
    yay_cache = os.path.join(home, ".cache", "yay")
    paru_cache = os.path.join(home, ".cache", "paru")
    
    tasks = [
        CleanTask(
            id="pacman",
            name="Pacman Cache",
            description="Remove all uninstalled packages from cache (keeps latest 3 versions for installed packages).",
            command=["pkexec", "paccache", "-r"]
        ),
        CleanTask(
            id="yay",
            name="AUR Cache (Yay)",
            description="Clear Yay package cache.",
            command=["sh", "-c", f'if [ -d "{yay_cache}" ]; then size=$(du -sh "{yay_cache}" | cut -f1); rm -rf "{yay_cache}"/*; echo "Freed $size"; else echo "Freed 0"; fi']
        ),
        CleanTask(
            id="paru",
            name="AUR Cache (Paru)",
            description="Clear Paru package cache.",
            command=["sh", "-c", f'if [ -d "{paru_cache}" ]; then size=$(du -sh "{paru_cache}" | cut -f1); rm -rf "{paru_cache}"/*; echo "Freed $size"; else echo "Freed 0"; fi']
        ),
        CleanTask(
            id="journal",
            name="Systemd Journal Logs",
            description="Vacuum systemd journal logs older than 2 weeks.",
            command=["pkexec", "journalctl", "--vacuum-time=2weeks"]
        ),
        CleanTask(
            id="coredump",
            name="Systemd Coredumps (Crash Reports)",
            description="Remove old crash reports and coredumps.",
            command=["pkexec", "sh", "-c", 'if [ -d "/var/lib/systemd/coredump" ]; then size=$(du -sh "/var/lib/systemd/coredump" | cut -f1); rm -rf "/var/lib/systemd/coredump"/*; echo "Freed $size"; else echo "Freed 0"; fi']
        ),
        CleanTask(
            id="user_cache",
            name="User .cache Directory",
            description="Clear the local user ~/.cache/ directory (Use with caution!).",
            command=["sh", "-c", f'if [ -d "{home}/.cache" ]; then size=$(du -sh "{home}/.cache" | cut -f1); rm -rf "{home}/.cache"/*; echo "Freed $size"; else echo "Freed 0"; fi']
        ),
        CleanTask(
            id="archclean",
            name="ArchClean (Full System Clean)",
            description="Launch the interactive 'archclean' tool in a new terminal window.",
            command=["sh", "-c", "for t in alacritty kitty konsole xfce4-terminal xterm; do if command -v $t >/dev/null; then $t -e archclean full; exit 0; fi; done; gnome-terminal -- archclean full"]
        )
    ]
    return tasks
