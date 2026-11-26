# Klipper and LBoizBridge

<p><a href="./README.md">Tiếng Việt (VN)</a> · <strong>English (EN)</strong></p>

## 1. Install the bridge

Install Python's `websockets` package:

```bash
sudo apt update
sudo apt install python3-websockets -y
```

Copy `lboizbridge.py` to `/home/pi`.

**Make the script executable:**

```bash
chmod +x /home/pi/lboizbridge.py
```

**Create a service to start the bridge automatically:**

```bash
sudo nano /etc/systemd/system/lboizbridge.service
```

Paste the following into the file:

```ini
[Unit]
Description=LboizBridge Python Service
After=network.target

[Service]
ExecStart=/usr/bin/python3 /home/pi/lboizbridge.py
WorkingDirectory=/home/pi
Restart=always
User=pi
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=multi-user.target
```

**Reload systemd, start the service, and enable it at boot:**

```bash
sudo systemctl daemon-reload
sudo systemctl start lboizbridge
sudo systemctl enable lboizbridge
```

**Check the service status:**

```bash
sudo systemctl status lboizbridge
```

## 2. Configure Klipper

**Set up `printer.cfg`:**

Copy the contents of the repository's `printer.cfg` into `config/printer.cfg` on the machine.

**Upload the macro file:**

Upload `macro.pnp.cfg` to the `config` directory.

> Make sure `printer.cfg` includes `[include macro.pnp.cfg]` so Klipper loads the macro file. After saving, select **Save & Restart** or run `FIRMWARE_RESTART` to apply the configuration.
