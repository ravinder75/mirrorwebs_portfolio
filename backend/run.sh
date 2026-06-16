#!/bin/bash
# ==============================================================================
# Mirrorwebs Web API Startup Script
# ==============================================================================

# Get the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"
cd "$SCRIPT_DIR"

# Activate virtualenv
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "Virtual environment (venv) not found. Please run installation first."
    exit 1
fi

echo "Starting Mirrorwebs Web API..."
python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
