#!/bin/bash
set -e

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$DIR"

# Check if venv was created in a different directory (moved)
if [ -d "venv" ]; then
    VENV_DIR=$(cat venv/.venv_dir 2>/dev/null || echo "")
    if [ "$VENV_DIR" != "$DIR" ]; then
        echo "Folder was moved. Recreating virtual environment..."
        rm -rf venv
    fi
fi

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "$DIR" > venv/.venv_dir
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing requirements..."
pip install -r requirements.txt

echo "Starting Arch Linux Cache Cleaner..."
python main.py
