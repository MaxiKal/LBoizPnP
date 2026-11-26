# Flashing Klipper firmware on the LBoiz LPC1769 board

<p><a href="./README.md">Tiếng Việt (VN)</a> · <strong>English (EN)</strong></p>

This guide explains how to install the Katapult bootloader and flash Klipper firmware on the **LPC1769** controller board using an **FT232RL** USB-to-UART adapter.

## Choose a flashing method

| | Method 1 | Method 2 |
| --- | --- | --- |
| **Environment** | Windows + Raspberry Pi | Linux only |
| **Flashing tools** | Flash Magic (Windows) + `flashtool.py` (Raspberry Pi) | `lpc21isp` + `flashtool.py` (Linux) |
| **Serial port** | `/dev/ttyAMA0` (Raspberry Pi UART) | `/dev/ttyUSB0` (FT232RL) |
| **Use this method if** | You already run Klipper on a Raspberry Pi and use Windows to flash the bootloader | You use Linux and want to flash from the command line |

---

<details>
<summary><h2>🅰️ Method 1: Windows + Raspberry Pi (Flash Magic)</h2></summary>

### Contents

- [1. Prepare the host and install dependencies](#1-prepare-the-host-and-install-dependencies)
- [2. Install KIAUH](#windows-install-kiauh)
- [3. Build Katapult](#windows-build-katapult)
- [4. Flash the DFU bootloader](#4-flash-the-dfu-bootloader)
- [5. Flash Katapult](#5-flash-katapult)
- [6. Build Klipper firmware](#windows-build-klipper)
- [7. Flash Klipper firmware](#7-flash-klipper-firmware)
- [Troubleshooting](#windows-troubleshooting)

### 1. Prepare the host and install dependencies

**Hardware:**

![FT232RL USB-to-UART adapter](images/image0.png)

- FT232RL USB-to-UART adapter

**Windows software:**

- [Flash Magic](https://www.flashmagictool.com/)
- [WinSCP](https://winscp.net/)

**Raspberry Pi:**

Install **Raspberry Pi OS Lite 64-bit**, then run:

```bash
sudo apt-get update && sudo apt-get install git -y
sudo raspi-config
```

In `raspi-config`:

1. Select **3: Interface Options**.
2. Select **6: Serial Port**.
3. For *Would you like a login shell to be accessible over serial?*, select **No**.
4. For *Would you like the serial port hardware to be enabled?*, select **Yes**.

Open the boot configuration file:

```bash
sudo nano /boot/firmware/config.txt
```

Add the following two lines at the **end of the file**:

```
enable_uart=1
dtoverlay=disable-bt
```

Next, open the kernel command-line file:

```bash
sudo nano /boot/firmware/cmdline.txt
```

Remove `console=serial0,115200` if present.

Finally, run:

```bash
sudo systemctl mask serial-getty@ttyAMA0.service
sudo reboot now
```

---

<a name="windows-install-kiauh"></a>

### 2. Install KIAUH

![KIAUH main menu](images/image1.png)

On the Raspberry Pi, run:

```bash
cd ~ && git clone https://github.com/dw-0/kiauh.git
./kiauh/kiauh.sh
```

From the KIAUH menu, install **Klipper → Moonraker → Mainsail** in that order.

---

<a name="windows-build-katapult"></a>

### 3. Build Katapult

![Katapult configuration in make menuconfig](images/image2.png)

On the Raspberry Pi, run:

```bash
cd ~ && git clone https://github.com/Arksine/katapult
cd katapult
make menuconfig
```

Use these settings in `menuconfig`:

| Setting | Value |
| ------------------------------------- | ------------------ |
| Microcontroller Architecture          | `LPC176x`          |
| Processor model                       | `LPC1769 (120MHz)` |
| Build Katapult deployment application | `Do not build`     |
| Communication interface               | `UART (P0.3/P0.2)` |

Then build Katapult:

```bash
make clean
make
```

**Transfer the file with WinSCP:**

1. Use WinSCP to connect to the Raspberry Pi.
2. Open `/home/pi/katapult/out`.
3. Copy `katapult.bin` to the Windows computer.

---

### 4. Flash the DFU bootloader

![Wiring the FT232RL adapter to the board](images/image3.png)

**Hardware connections:**

Connect the FT232RL adapter to the LBoiz board:

| FT232RL | LBoiz |
| ------- | ----- |
| GND     | GND   |
| TX      | RX    |
| RX      | TX    |

Supply **+24 V** to the LBoiz board.

**Put the board in ISP mode:**

1. Press and hold **Boot**.
2. Press **Reset** while holding **Boot**.
3. Release **Reset**, then release **Boot**.

**Configure Flash Magic:**

| Setting | Value |
| ----------- | ------------------------------------ |
| Device      | `LPC1769`                            |
| Serial Port | COM port assigned to the FT232RL |
| Baudrate    | `57600`                              |
| Erase       | `Sectors used by file`               |
| Firmware | Select `DFU-Bootloader.hex` |
| Options | Select `Verify after Programming` |

Select **Start** and wait for flashing to complete, then press **Reset** on the LBoiz board.

---

### 5. Flash Katapult

![Flash Magic settings for Katapult](images/image4.png)

Use Flash Magic to write the Katapult image:

1. Re-enter ISP mode using the Boot and Reset sequence in step 4.
2. Apply these settings:
   - **Erase:** `Entire device`
   - **Firmware:** Select `katapult.bin`.
   - Keep the other settings from the bootloader flashing step.
3. Select **Start** and wait for flashing to complete.
4. Press **Reset** on the LBoiz board.

---

<a name="windows-build-klipper"></a>

### 6. Build Klipper firmware

![Klipper settings in make menuconfig](images/image5.png)

```bash
cd klipper
make menuconfig
```

Use these settings:

| Setting | Value |
| ---------------------------- | ------------------ |
| Microcontroller Architecture | `LPC176x`          |
| Processor model              | `LPC1769 (120MHz)` |
| Bootloader offset            | `16KiB`            |
| Communication interface      | `USB`              |

```bash
make clean
make
```

---

### 7. Flash Klipper firmware

![Flashing Klipper firmware with flashtool.py](images/image6.png)

**Hardware connections:**

Connect the Raspberry Pi to the LBoiz board:

| Raspberry Pi | LBoiz |
| ------------ | ----- |
| GND          | GND   |
| TX           | RX    |
| RX           | TX    |

Install the Python serial library:

```bash
sudo apt install python3-serial
```

Flash the firmware:

```bash
cd ~ && python3 ~/katapult/scripts/flashtool.py -d /dev/ttyAMA0 -b 250000 -f ~/klipper/out/klipper.bin
```

After flashing succeeds, press **Reset** on the LBoiz board.

---

<a name="windows-troubleshooting"></a>

### Troubleshooting

- **The tool stops at “Attempting to connect to bootloader”** → Press **Reset** on the LBoiz board.
- **`FlashError: Serial device /dev/ttyAMA0 in use`** → Klipper is using the serial port. Stop it first:

  ```bash
  sudo systemctl stop klipper
  ```

  Flash the firmware again, then restart Klipper:

  ```bash
  sudo systemctl start klipper
  ```

</details>

---

<details>
<summary><h2>🅱️ Method 2: Linux only (lpc21isp)</h2></summary>

This method flashes the board directly from a Linux computer using the **FT232RL** adapter.

### 1. Preparation

**Hardware:**

![FT232RL USB-to-UART adapter](images/image0.png)

- FT232RL USB-to-UART adapter

**Software:**

Install Python 3, Git, and the required packages:

```bash
sudo apt-get update
sudo apt-get install git python3 python3-serial -y
sudo apt-get install lpc21isp -y
```

Check whether Linux detects the FT232RL adapter:

```bash
ls /dev/ttyUSB*
```

If `/dev/ttyUSB0` appears, Linux has detected the adapter. To check further, run:

```bash
dmesg | grep -i ftdi
```

### 2. Install KIAUH

![KIAUH main menu](images/image1.png)

On Linux, run:

```bash
cd ~ && git clone https://github.com/dw-0/kiauh.git
./kiauh/kiauh.sh
```

From the KIAUH menu, install **Klipper → Moonraker → Mainsail** in that order.

### 3. Build Katapult

![Katapult configuration in make menuconfig](images/image2.png)

```bash
cd ~ && git clone https://github.com/Arksine/katapult
cd katapult
make menuconfig
```

Use these settings in `menuconfig`:

| Setting | Value |
| ------------------------------------- | ------------------ |
| Microcontroller Architecture          | `LPC176x`          |
| Processor model                       | `LPC1769 (120MHz)` |
| Build Katapult deployment application | `Do not build`     |
| Communication interface               | `UART (P0.3/P0.2)` |

Then build Katapult:

```bash
make clean
make
```

The `katapult.bin` file is in `~/katapult/out`.

### 4. Build Klipper firmware

![Klipper settings in make menuconfig](images/image5.png)

```bash
cd ~/klipper
make menuconfig
```

Use these settings:

| Setting | Value |
| ---------------------------- | ------------------ |
| Microcontroller Architecture | `LPC176x`          |
| Processor model              | `LPC1769 (120MHz)` |
| Bootloader offset            | `16KiB`            |
| Communication interface      | `USB`              |

```bash
make clean
make
```

### 5. Connect the hardware

Connect the FT232RL adapter to the LBoiz board:

| FT232RL | LBoiz |
| ------- | ----- |
| GND     | GND   |
| TX      | RX    |
| RX      | TX    |

Supply **+24 V** to the LBoiz board.

### 6. Flash the DFU bootloader

**Put the board in ISP mode:**

1. Unplug the FT232RL adapter from the computer.
2. Press and hold **ISP** and **RESET**.
3. Plug the FT232RL adapter back into the computer.
4. Release **ISP** and **RESET**.

**Flash the bootloader** from the directory containing `DFU-Bootloader.hex`:

```bash
lpc21isp -control -wipe DFU-Bootloader.hex /dev/ttyUSB0 115200 12000
```

### 7. Flash Katapult

5. Re-enter ISP mode by repeating steps 1–4 in section 6.
6. Flash `katapult.bin`:

   ```bash
   cd ~/katapult/out
   lpc21isp -control -wipe -bin katapult.bin /dev/ttyUSB0 115200 12000
   ```

7. When flashing finishes, **leave RESET untouched**.

### 8. Flash Klipper

![Flashing Klipper firmware with flashtool.py](images/image6.png)

8. Run:

   ```bash
   cd ~ && python3 ~/katapult/scripts/flashtool.py -d /dev/ttyUSB0 -b 250000 -f ~/klipper/out/klipper.bin
   ```

9. After flashing succeeds, press **RESET** on the LBoiz board.

### Troubleshooting

- **`/dev/ttyUSB0` is missing** → Check the USB cable or unplug and reconnect the FT232RL adapter.
- **`Permission denied` when accessing `/dev/ttyUSB0`** → Add your user to the `dialout` group, then sign out and back in:

  ```bash
  sudo usermod -aG dialout $USER
  ```

- **The tool stops at “Attempting to connect to bootloader”** → Press **RESET** on the LBoiz board.
- **`FlashError: Serial device ... in use`** → Another process is using the serial port. If Klipper is running on the Linux computer, stop it before flashing:

  ```bash
  sudo systemctl stop klipper
  ```

  After flashing, restart Klipper:

  ```bash
  sudo systemctl start klipper
  ```

</details>
