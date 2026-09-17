# Hướng dẫn nạp Firmware Klipper cho mạch LPC1769 (LBoiz)

Hướng dẫn này mô tả toàn bộ quy trình cài đặt và nạp firmware Klipper thông qua Katapult (bootloader) cho board điều khiển sử dụng vi điều khiển **LPC1769**, sử dụng Raspberry Pi làm host và mạch nạp **FT232RL**.

## Mục lục

- [1. Chuẩn bị và cập nhật thư viện cần thiết](#1-chuẩn-bị-và-cập-nhật-thư-viện-cần-thiết)
- [2. Cài đặt KIAUH](#2-cài-đặt-kiauh)
- [3. Cài đặt firmware Katapult](#3-cài-đặt-firmware-katapult)
- [4. Flash DFU-Bootloader](#4-flash-dfu-bootloader)
- [5. Flash firmware Katapult](#5-flash-firmware-katapult)
- [6. Cài đặt firmware Klipper](#6-cài-đặt-firmware-klipper)
- [7. Flash cấu hình firmware](#7-flash-cấu-hình-firmware)
- [8. Cài đặt file Bridge](#8-cài-đặt-file-bridge)
- [Lưu ý / Xử lý lỗi thường gặp](#lưu-ý--xử-lý-lỗi-thường-gặp)

---

## 1. Chuẩn bị và cập nhật thư viện cần thiết

**Phần cứng:**

![Mạch nạp FT232RL](images/image0.png)
- Mạch nạp FT232RL

**Phần mềm (Windows):**

- [Flash Magic](https://www.flashmagictool.com/)
- [WinSCP](https://winscp.net/)

**Raspberry Pi:**

Cài đặt **Raspberry Pi OS Lite 64-bit**, sau đó chạy:

```bash
sudo apt-get update && sudo apt-get install git -y
sudo raspi-config
```

Trong `raspi-config`:

1. Chọn **3: Interface Options**
2. Chọn **6: Serial Port**
3. *Would you like a login shell to be accessible over serial?* → chọn **No**
4. *Would you like the serial port hardware to be enabled?* → chọn **Yes**

Chỉnh file cấu hình boot:

```bash
sudo nano /boot/firmware/config.txt
```

Chèn 2 dòng sau vào **cuối file**:

```
enable_uart=1
dtoverlay=disable-bt
```

Tiếp theo, chỉnh file cmdline:

```bash
sudo nano /boot/firmware/cmdline.txt
```

Tìm và xoá cụm `console=serial0,115200` (nếu có).

Cuối cùng:

```bash
sudo systemctl mask serial-getty@ttyAMA0.service
sudo reboot now
```

---

## 2. Cài đặt KIAUH

![Giao diện chính KIAUH](images/image1.png)

Trên Raspberry Pi, chạy:

```bash
cd ~ && git clone https://github.com/dw-0/kiauh.git
./kiauh/kiauh.sh
```

Trong menu KIAUH, cài đặt lần lượt: **Klipper → Moonraker → Mainsail**.

---

## 3. Cài đặt firmware Katapult

![Cấu hình Katapult qua make menuconfig](images/image2.png)

Trên Raspberry Pi:

```bash
cd ~ && git clone https://github.com/Arksine/katapult
cd katapult
make menuconfig
```

Trong `menuconfig`, cấu hình như sau:

| Mục                                   | Giá trị            |
| ------------------------------------- | ------------------ |
| Microcontroller Architecture          | `LPC176x`          |
| Processor model                       | `LPC1769 (120MHz)` |
| Build Katapult deployment application | `Do not build`     |
| Communication interface               | `UART (P0.3/P0.2)` |

Sau đó build:

```bash
make clean
make
```

**Chuyển file bằng WinSCP:**

1. Truy cập vào Raspberry Pi qua WinSCP.
2. Trỏ đến thư mục `/home/pi/katapult/out`.
3. Copy file `katapult.bin` về máy Windows.

---

## 4. Flash DFU-Bootloader

![Sơ đồ kết nối mạch nạp FT232RL với board](images/image3.png)

**Kết nối phần cứng:**

Kết nối mạch FT232RL với board LBoiz:

| FT232RL | LBoiz |
| ------- | ----- |
| GND     | GND   |
| TX      | RX    |
| RX      | TX    |

Cấp nguồn **+24V** cho mạch LBoiz.

**Đưa mạch vào chế độ ISP:**

1. Nhấn giữ nút **Boot**.
2. Nhấn **Reset** (vẫn giữ nút Boot).
3. Nhả **Reset**, sau đó nhả **Boot**.

**Cấu hình Flash Magic:**

| Thông số    | Giá trị                              |
| ----------- | ------------------------------------ |
| Device      | `LPC1769`                            |
| Serial Port | Cổng COM tương ứng với FT232RL       |
| Baudrate    | `57600`                              |
| Erase       | `Sectors used by file`               |
| Firmware    | Trỏ đến file `DFU-Bootloader.hex`    |
| Options     | Tick chọn `Verify after Programming` |

Nhấn **Start** và chờ quá trình flash bootloader hoàn tất, sau đó nhấn **Reset** trên mạch LBoiz.

---

## 5. Flash firmware Katapult

![Cấu hình Flash Magic khi nạp Katapult](images/image4.png)

Flash file Katapult bằng Flash Magic:

1. Đưa mạch vào lại chế độ ISP (thực hiện lại bước Boot/Reset ở mục 4).
2. Cấu hình:
   - **Erase:** `Entire device`
   - **Firmware:** Trỏ đến file `katapult.bin`
   - Các cấu hình khác giữ tương tự bước flash bootloader.
3. Nhấn **Start** và chờ quá trình flash firmware hoàn tất.
4. Nhấn **Reset** trên mạch LBoiz.

---

## 6. Cài đặt firmware Klipper

![Cấu hình Klipper qua make menuconfig](images/image5.png)

```bash
cd klipper
make menuconfig
```

Cấu hình như sau:

| Mục                          | Giá trị            |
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

## 7. Flash cấu hình firmware

![Nạp firmware Klipper bằng flashtool.py](images/image6.png)

**Kết nối phần cứng:**

Kết nối Raspberry Pi với mạch LBoiz:

| Raspberry Pi | LBoiz |
| ------------ | ----- |
| GND          | GND   |
| TX           | RX    |
| RX           | TX    |

Cài thư viện Python serial:

```bash
sudo apt install python3-serial
```

Nạp firmware:

```bash
cd ~ && python3 ~/katapult/scripts/flashtool.py -d /dev/ttyAMA0 -b 250000 -f ~/klipper/out/klipper.bin
```

Sau khi nạp thành công, nhấn **Reset** trên mạch LBoiz.

---

## 8. Cài đặt file Bridge
 
Cài đặt thư viện `websockets` cho Python:
 
```bash
sudo apt update
sudo apt install python3-websockets -y
```
 
Copy file `lboizbridge.py` vào thư mục `/home/pi`.
 
**Cấp quyền thực thi:**
 
```bash
chmod +x /home/pi/lboizbridge.py
```
 
**Tạo service để tự khởi chạy:**
 
```bash
sudo nano /etc/systemd/system/lboizbridge.service
```
 
Dán nội dung sau vào file:
 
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
 
**Reload systemd và khởi động service:**
 
```bash
sudo systemctl daemon-reload
sudo systemctl start lboizbridge
sudo systemctl enable lboizbridge
```
 
**Kiểm tra trạng thái service:**
 
```bash
sudo systemctl status lboizbridge
```
 
---
 
## Lưu ý / Xử lý lỗi thường gặp
 
- **Treo ở dòng "Attempting to connect to bootloader"** → Nhấn nút **Reset** trên mạch LBoiz.
- **Lỗi `FlashError: Serial device /dev/ttyAMA0 in use`** → Do Klipper đang chiếm cổng serial. Khắc phục:
```bash
  sudo systemctl stop klipper
```
  Sau đó flash lại firmware, rồi khởi động lại Klipper:
```bash
  sudo systemctl start klipper
```
