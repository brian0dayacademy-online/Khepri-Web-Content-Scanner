#!/bin/bash

# Khepri Setup Script

echo ""
echo " ____  __.__                        .__ "
echo "|    |/ _|  |__   ____ _____________|__|"
echo "|      < |  |  \_/ __ \\____ \_  __ \  |"
echo "|    |  \|   Y  \  ___/|  |_> >  | \/  |"
echo "|____|__ \___|  /\___  >   __/|__|  |__|"
echo "        \/    \/     \/|__|             "
echo ""
echo "Khepri Installation Script"
echo "========================================"
echo ""

# Check for Python 3
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"

# Check for pip
if ! command -v pip3 &> /dev/null && ! command -v pip &> /dev/null; then
    echo "❌ pip is not installed. Please install pip."
    exit 1
fi

echo "✓ pip found"

# Install requirements
echo ""
echo "Installing dependencies..."
echo "========================================"

if [ -f requirements.txt ]; then
    pip3 install -r requirements.txt --break-system-packages 2>/dev/null || pip install -r requirements.txt
    if [ $? -eq 0 ]; then
        echo "✓ Dependencies installed successfully"
    else
        echo "❌ Failed to install dependencies"
        exit 1
    fi
else
    echo "Installing aiohttp and rich..."
    pip3 install aiohttp rich --break-system-packages 2>/dev/null || pip install aiohttp rich
fi

# Make scripts executable
echo ""
echo "Setting permissions..."
echo "========================================"
chmod +x khepri.py 2>/dev/null
chmod +x examples.py 2>/dev/null
echo "✓ Permissions set"

# Verify installation
echo ""
echo "Verifying installation..."
echo "========================================"

python3 -c "import aiohttp; import rich" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✓ All dependencies verified"
else
    echo "❌ Dependency verification failed"
    exit 1
fi

# Done
echo ""
echo "========================================"
echo "✓ Installation complete!"
echo "========================================"
echo ""
echo "Quick start:"
echo "  python3 khepri.py -u http://example.com -w sample-wordlist.txt"
echo ""
echo "For more examples:"
echo "  python3 examples.py"
echo ""
echo "For help:"
echo "  python3 khepri.py --help"
echo ""