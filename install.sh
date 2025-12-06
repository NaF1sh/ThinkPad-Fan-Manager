#!/bin/bash

# Install dependencies
echo "Installing Python Tkinter..."
apt-get update
apt-get install -y python3-tk

# Make the python script executable (optional, but good practice if we link it)
chmod +x /home/nafis/Nafis/Codes/Softwares/ThinkPadFanControl/fan_control.py

# Create a Desktop Entry
echo "Creating Desktop Shortcut..."

DESKTOP_FILE="/usr/share/applications/thinkpad-fan-control.desktop"

cat <<EOF > $DESKTOP_FILE
[Desktop Entry]
Name=ThinkPad Fan Control
Comment=Control Fan Speed manually
Exec=sudo /usr/bin/python3 /home/nafis/Nafis/Codes/Softwares/ThinkPadFanControl/fan_control.py
Icon=utilities-system-monitor
Terminal=true
Type=Application
Categories=System;Utility;
EOF

# Note: Terminal=true is set because it asks for sudo password. 
# Alternatively, we could use pkexec but that requires policy kit setup which is complex.
# Running in terminal allows the user to type the password.

echo "Installation Complete!"
echo "You can find 'ThinkPad Fan Control' in your application menu, or run it via terminal:"
echo "sudo python3 /home/nafis/Nafis/Codes/Softwares/ThinkPadFanControl/fan_control.py"
