# ThinkPad Fan Control

A simple graphical utility to manually control the cooling fan on Lenovo ThinkPad T14 Gen 1 (and likely others).

> [!WARNING]
> **Use at your own risk.**
> Manually stopping the fan (Level 0) or setting it too low during heavy load can cause your CPU/Hardware to overheat and potentially shut down or sustain damage.
> The "Auto" mode is the safest default managed by the usage BIOS/Firmware.

## Requirements
* Linux (Mint/Ubuntu/Debian recommended)
* `python3`
* `python3-tk`
* Root privileges (`sudo`) to write to `/proc/acpi/ibm/fan`

## Installation
1. Open a terminal in the directory where you downloaded this project.
2. Run the install script with sudo:
   ```bash
   sudo ./install.sh
   ```

## Usage
### From Application Menu
Search for **ThinkPad Fan Control** in your menu and launch it. A terminal window will open asking for your password (since it requires `sudo`).

### From Terminal
Run the python script directly with sudo from the project's root directory:
```bash
# Ensure you navigate to the directory containing 'fan_control.py'
sudo python3 fan_control.py
