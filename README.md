# ThinkPad Fan Control

A simple graphical utility to manually control the cooling fan on Lenovo ThinkPad T14 Gen 1 (and likely others).

> [!WARNING]
> **Use at your own risk.**
> Manually stopping the fan (Level 0) or setting it too low during heavy load can cause your CPU/Hardware to overheat and potentially shut down or sustain damage.
> The "Auto" mode is the safest default managed by the usage BIOS/Firmware.

## Requirements
- Linux (Mint/Ubuntu/Debian recommended)
- `python3`
- `python3-tk`
- Root privileges (`sudo`) to write to `/proc/acpi/ibm/fan`

## Installation
1. Open a terminal in this directory.
2. Run the install script with sudo:
   ```bash
   sudo ./install.sh
   ```

## Usage
### From Application Menu
Search for **ThinkPad Fan Control** in your menu and launch it. A terminal window will open asking for your password (since it requires `sudo`).

### From Terminal
Run the python script directly with sudo:
```bash
cd /home/nafis/Nafis/Codes/Softwares/ThinkPadFanControl/
sudo python3 fan_control.py
```

## Features
- **Professional Dashboard**: Clean, industrial design matching the ThinkPad aesthetic.
- **Visuals**:
    - **RPM Monitor**: Big, clear typography.
    - **Temp Graph**: Historical temperature trend with gridlines.
- **Controls**:
    - **Auto (BIOS)**: Default system cooling.
    - **Max Turbo**: Hardware-limit fan speed.
    - **Levels 0-7**: Precise manual control tables.
## Compatibility
- **Supported Devices**: Most Lenovo ThinkPad models (T-Series, X-Series, P-Series, L-Series) running Linux.
- **Requirements**:
    - Kernel module `thinkpad_acpi` must be loaded.
    - Kernel parameter `fan_control=1` must be enabled (the installer handles this setup).

## Safety
- Auto-restores safe defaults on exit.

## License
This project is open source. Feel free to modify and distribute.

## Disclaimer
This software controls hardware components. The author is not responsible for any damage caused by overheating or misuse. Use at your own risk.
