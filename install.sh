#!/bin/bash

echo "==================================="
echo "Installing Suspicious Object Detection System"
echo "==================================="

# Install Python dependencies
echo "Installing Python packages..."
pip install --break-system-packages -r requirements.txt

echo ""
echo "==================================="
echo "Installation Complete!"
echo "==================================="
echo ""
echo "To run the detector:"
echo "  python suspicious_object_detector.py"
echo ""
