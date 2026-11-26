# OpenPnP–Klipper bridge setup

<p><a href="./README.md">Tiếng Việt (VN)</a> · <strong>English (EN)</strong></p>

This guide covers preparing the host and setting up the bridge that connects OpenPnP to Klipper.

## 1. Prerequisites

The host, such as a Raspberry Pi, needs **Klipper** and the **Moonraker** API.

Use [KIAUH](https://github.com/dw-0/kiauh) to install Klipper, Moonraker, and a web interface.

Install the Python dependencies for the bridge on the Raspberry Pi:

```bash
pip3 install websockets aiohttp
```

On Windows, use **WinSCP** to transfer files to the Pi and **PuTTY** to connect over SSH.

## 2. Load the Klipper configuration

1. Open the machine's IP address in a browser to access Mainsail or Fluidd.
2. Open **Machine** or **Configuration**.
3. Upload `printer.cfg` and `macro.cfg` to the Klipper configuration directory.
4. Select **Save & Restart** to reload the configuration.

## 3. Transfer the bridge script with WinSCP

1. Connect to the Klipper host using **WinSCP**.
2. In the remote pane on the right, open `/home/pi/`.
3. Drag the bridge script, for example `pnp_klipper_bridge.py`, into that folder.

## 4. Run the bridge at startup

1. Connect to the Raspberry Pi over SSH with **PuTTY**.
2. Create the systemd service file:
   ```bash
   sudo nano /etc/systemd/system/pnp_bridge.service
   ```
3. Paste the following into the file. In PuTTY, you can right-click to paste.
   ```ini
   [Unit]
   Description=OpenPnP to Klipper Bridge
   After=network.target moonraker.service

   [Service]
   Type=simple
   User=pi
   WorkingDirectory=/home/pi
   ExecStart=/usr/bin/python3 /home/pi/pnp_klipper_bridge.py
   Restart=always
   RestartSec=3

   [Install]
   WantedBy=multi-user.target
   ```
4. Press **Ctrl + X**, then **Y** and **Enter** to save.
5. Enable the service at startup and start it:
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl enable pnp_bridge
   sudo systemctl start pnp_bridge
   ```
