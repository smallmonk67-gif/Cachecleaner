<div align="center">
  <img src="icon_no_bg.png" alt="Arch Linux Cache Cleaner Logo" width="150"/>
  <h1>Arch Linux Cache Cleaner</h1>
</div>

A modern, fast, and portable GUI cache cleaner specifically designed for Arch Linux. Built with Python and PyQt6.

## Features

- **Pacman Cache**: Safely removes uninstalled packages while keeping the 3 most recent versions of installed packages (`paccache`).
- **AUR Cache (Yay/Paru)**: Quickly clears out old built packages from popular AUR helpers.
- **Systemd Journals**: Vacuums old systemd journal logs keeping only the last 2 weeks to free up system drive space.
- **Systemd Coredumps**: Removes large, old crash reports and coredump files.
- **User `.cache`**: (Optional) Clears out your personal `~/.cache/` directory.
- **ArchClean Integration**: Need a deeper clean? Seamlessly launch the interactive `archclean` CLI wizard in a native terminal window directly from the app.

## Portability

The application is fully portable! You can move the folder anywhere on your system or run it from a USB drive. 
The included `run.sh` script automatically detects if the folder has been moved and self-heals the Python virtual environment on the fly.

## How to Run

1. Make sure the run script is executable:
   ```bash
   chmod +x run.sh
   ```
2. Launch the application:
   ```bash
   ./run.sh
   ```
   *(The script will automatically create a virtual environment, install the required `PyQt6` dependencies, and launch the GUI.)*

## Requirements

- Python 3
- **Python Dependencies**: Listed in `requirements.txt` (including `PyQt6`). These are automatically installed into a virtual environment if you use `./run.sh`.
- `pacman-contrib` (for `paccache`)
- `yay` or `paru` (optional, for AUR cleaning)
- `archclean` (optional, available in the AUR for deep cleaning)
