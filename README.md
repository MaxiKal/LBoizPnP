<h1 align="center">LBoizPnP</h1>

<p align="center"><a href="#language-vi">Tiếng Việt (VN)</a> · <a href="#language-en">English (EN)</a></p>

<a name="language-vi"></a>

## Tiếng Việt

<p align="center">
  <strong>Máy gắp đặt linh kiện SMT phát triển từ LumenPnP</strong><br>
  LBoizPnP là bản tùy biến từ dự án <a href="https://github.com/opulo-inc/lumenpnp">LumenPnP của Opulo</a>, với bộ khung chân riêng, đầu hút Juki và mainboard tự phát triển dựa trên LPC1769.
  <br>Phần mềm điều khiển gắp đặt là <a href="./OpenPnP">OpenPnP</a> hoặc phần mềm tương đương có thể tích hợp với Klipper.
</p>

<p align="center">
  <img src="./Images/LBoizPnP.png" alt="Phối cảnh 3D của máy LBoizPnP, thể hiện bộ khung chân và cụm đầu hút trên dầm trục X" width="860">
</p>

<p align="center">
  <a href="#vi-hardware">Phần cứng</a> ·
  <a href="#vi-architecture">Kiến trúc</a> ·
  <a href="#vi-resources">Tài liệu thiết kế</a> ·
  <a href="#vi-getting-started">Bắt đầu</a> ·
  <a href="#vi-status">Tiến độ</a>
</p>

<a name="vi-hardware"></a>

### Những điểm thay đổi so với LumenPnP

| Hạng mục | Thiết kế trên LBoizPnP |
| --- | --- |
| **Bộ khung chân** | Dùng bộ chân trước và sau theo thiết kế riêng, kết hợp với khung nhôm định hình. [Xem mô hình khung và các chi tiết in 3D](./3D/STLs). |
| **Đầu hút Juki** | Cụm đầu gắp dùng nozzle Juki. Bơm chân không và van điện từ điều khiển thao tác hút và nhả linh kiện. |
| **Mainboard LPC1769** | Bo mạch điều khiển tự phát triển trên KiCad, dùng MCU LPC1769, hỗ trợ driver bước TMC2209 qua UART và có ngõ điều khiển bơm, van, đèn camera. [Xem tài liệu mainboard](./PCB/README.md). |

<p align="center">
  <img src="./PCB/images/LPC1769_LBoizPnP_v1.2.png" alt="Phối cảnh mặt trên mainboard LBoizPnP v1.2, với MCU LPC1769 và các khe driver động cơ" width="540"><br>
  <em>Mainboard LBoizPnP v1.2 · Phối cảnh 3D</em>
</p>

<a name="vi-architecture"></a>

### Kiến trúc điều khiển

Luồng dưới đây dùng OpenPnP. Nếu dùng phần mềm tương đương, cần có giao tiếp tương thích để gửi lệnh điều khiển đến Klipper.

**OpenPnP → LBoizBridge → Moonraker → Klipper → Mainboard LPC1769**

- **OpenPnP** quản lý công việc gắp đặt, tọa độ linh kiện và xử lý ảnh từ camera trên và dưới.
- **LBoizBridge và Moonraker** chuyển lệnh G-code từ OpenPnP tới Klipper.
- **Klipper** phối hợp giữa máy chủ và MCU LPC1769 để lập lịch và thực thi chuyển động. Mainboard kết nối với driver động cơ, công tắc hành trình, bơm, van và đèn camera.

<a name="vi-resources"></a>

### Tài liệu thiết kế và cấu hình

| Tài liệu | Nội dung |
| --- | --- |
| [Cơ khí · STL và 3MF](./3D/STLs) | File mô hình khung, chân máy, gá camera và các chi tiết lắp ráp. |
| [Điện tử · Mainboard và PCB](./PCB/README.md) | Giới thiệu bo điều khiển. Gói thiết kế được lưu theo ngày trong [PCB/Mainboard](./PCB/Mainboard). |
| [BOM mainboard · 2026-09-20](./PCB/Mainboard/FAB_2026-09-20/BOM) | Ví dụ về bộ danh sách linh kiện đi kèm một gói gia công. Khi đặt linh kiện, dùng BOM trong cùng gói với bo mạch đã chọn. |
| [Firmware · LPC1769](./Bootloader_Firmware/README.md) | Hướng dẫn nạp DFU bootloader, Katapult và firmware Klipper. |
| [Klipper · Bridge và cấu hình](./Klipper/README.md) | Cài LBoizBridge và cấu hình các tệp `printer.cfg`, `macro.pnp.cfg`. |
| [OpenPnP · Cấu hình máy](./OpenPnP) | Các bản lưu cấu hình theo ngày và [pipeline thị giác mẫu](./OpenPnP/README.md). |
| [Cây dữ liệu](./DATA_TREE.md) | Bản chụp cây thư mục và tệp của kho dự án. |

<a name="vi-getting-started"></a>

### Bắt đầu

1. Với phần cơ khí, xem [mô hình khung và chi tiết in 3D](./3D/STLs) để nhận diện bộ chân và các gá lắp.
2. Chọn đúng gói [thiết kế mainboard](./PCB/Mainboard) theo phiên bản bo. Tra sơ đồ nguyên lý trước khi nối nguồn, động cơ và công tắc hành trình.
3. Nạp firmware theo [hướng dẫn LPC1769](./Bootloader_Firmware/README.md), sau đó thiết lập [Klipper và LBoizBridge](./Klipper/README.md) với cấu hình phù hợp với phần cứng.
4. Mở [OpenPnP](./OpenPnP). Kiểm tra chiều trục và công tắc hành trình trước khi chạy `Home All`, sau đó hiệu chuẩn camera, đầu hút và vị trí gắp đặt.

<a name="vi-status"></a>

### Tiến độ theo hồ sơ dự án

Bảng này tóm tắt trạng thái trong tài liệu gốc. Tra các bản lưu theo ngày ở trên để xem hồ sơ thiết kế và cấu hình tương ứng.

| Phân hệ | Trạng thái ghi nhận |
| --- | --- |
| Cơ khí | Đã lắp ráp khung máy và cụm trục. |
| Tích hợp phần mềm | Đã thiết lập giao tiếp giữa OpenPnP và Klipper. |
| Mainboard LPC1769 | Có hồ sơ thiết kế và các gói gia công theo ngày. |
| Chuyển động | Đang tinh chỉnh thông số trục và kiểm tra độ lặp lại. |
| Thị giác máy | Có pipeline mẫu cho camera dưới và fiducial. Đang tích hợp hệ thống camera. |
| Feeder tự động | Chưa triển khai theo trạng thái ghi nhận trong tài liệu gốc. |

### Ghi công

Cảm ơn Opulo và cộng đồng LumenPnP đã công bố thiết kế làm nền tảng cho LBoizPnP. [Kho nguồn LumenPnP](https://github.com/opulo-inc/lumenpnp)

[English (EN)](#language-en)

---

<a name="language-en"></a>

## English

[Tiếng Việt (VN)](#language-vi)

<p align="center">
  <strong>An SMT pick-and-place machine based on LumenPnP</strong><br>
  LBoizPnP is a modified build of <a href="https://github.com/opulo-inc/lumenpnp">Opulo’s LumenPnP</a>, with a custom frame and leg design, a Juki nozzle, and an in-house LPC1769 mainboard.
  <br>Use <a href="./OpenPnP">OpenPnP</a> or equivalent pick-and-place software that can integrate with Klipper.
</p>

<p align="center">
  <img src="./Images/LBoizPnP.png" alt="3D render of LBoizPnP showing the custom frame legs and the toolhead on the X-axis gantry" width="860">
</p>

<p align="center">
  <a href="#en-hardware">Hardware</a> ·
  <a href="#en-architecture">Architecture</a> ·
  <a href="#en-resources">Design files</a> ·
  <a href="#en-getting-started">Getting started</a> ·
  <a href="#en-status">Status</a>
</p>

<a name="en-hardware"></a>

### What changed from LumenPnP

| Area | LBoizPnP design |
| --- | --- |
| **Frame and legs** | Custom front and rear legs mount to an aluminum extrusion frame. [Browse frame and printable part models](./3D/STLs). |
| **Juki nozzle** | The toolhead uses a Juki nozzle. A vacuum pump and solenoid valve control component pickup and release. |
| **LPC1769 mainboard** | The in-house KiCad board uses an LPC1769 MCU, supports TMC2209 stepper drivers over UART, and provides outputs for the vacuum pump, valve, and camera lighting. [See the mainboard documentation](./PCB/README.md). |

<p align="center">
  <img src="./PCB/images/LPC1769_LBoizPnP_v1.2.png" alt="Top view of the LBoizPnP v1.2 mainboard with the LPC1769 MCU and stepper driver sockets" width="540"><br>
  <em>LBoizPnP v1.2 mainboard · 3D render</em>
</p>

<a name="en-architecture"></a>

### Control architecture

The flow below uses OpenPnP. Equivalent software needs a compatible interface to send control commands to Klipper.

**OpenPnP → LBoizBridge → Moonraker → Klipper → LPC1769 mainboard**

- **OpenPnP** manages placement jobs, component coordinates, and image processing for the top and bottom cameras.
- **LBoizBridge and Moonraker** relay G-code commands from OpenPnP to Klipper.
- **Klipper** coordinates the host and the LPC1769 MCU to schedule and execute motion. The mainboard connects to the stepper drivers, endstops, pump, valve, and camera lighting.

<a name="en-resources"></a>

### Design and configuration files

| Resource | Contents |
| --- | --- |
| [Mechanical · STL and 3MF](./3D/STLs) | Models for the frame, legs, camera mounts, and other assembly parts. |
| [Electronics · Mainboard and PCB](./PCB/README.md) | Mainboard overview. Dated design packages are in [PCB/Mainboard](./PCB/Mainboard). |
| [Mainboard BOM · 2026-09-20](./PCB/Mainboard/FAB_2026-09-20/BOM) | An example of the parts lists included with a fabrication package. Use the BOM from the same package as your board when ordering parts. |
| [Firmware · LPC1769](./Bootloader_Firmware/README.md) | Flashing instructions for the DFU bootloader, Katapult, and Klipper firmware. |
| [Klipper · Bridge and configuration](./Klipper/README.md) | LBoizBridge installation and setup for `printer.cfg` and `macro.pnp.cfg`. |
| [OpenPnP · Machine configuration](./OpenPnP) | Dated configuration snapshots and [example vision pipelines](./OpenPnP/README.md). |
| [Repository file tree](./DATA_TREE.md) | Snapshot of the project’s files and directories. |

<a name="en-getting-started"></a>

### Getting started

1. Start with the [frame and printable part models](./3D/STLs) to identify the legs and mounts.
2. Choose the [mainboard design package](./PCB/Mainboard) that matches your board revision. Check the schematic before connecting power, motors, and endstops.
3. Follow the [LPC1769 flashing guide](./Bootloader_Firmware/README.md), then set up [Klipper and LBoizBridge](./Klipper/README.md) with a configuration that matches your hardware.
4. Open [OpenPnP](./OpenPnP). Check axis directions and endstops before running `Home All`, then calibrate the cameras, nozzle, and pick-and-place locations.

<a name="en-status"></a>

### Documented project status

This table summarizes the status recorded in the original project documentation. See the dated snapshots above for the corresponding design and configuration files.

| Subsystem | Recorded status |
| --- | --- |
| Mechanical | Frame and axis assemblies installed. |
| Software integration | Communication between OpenPnP and Klipper set up. |
| LPC1769 mainboard | Design files and dated fabrication packages available. |
| Motion | Axis tuning and repeatability checks in progress. |
| Machine vision | Example bottom-camera and fiducial pipelines available. Camera integration is in progress. |
| Automatic feeders | The original project documentation records this work as pending. |

### Credits

Thanks to Opulo and the LumenPnP community for publishing the design that LBoizPnP builds on. [LumenPnP source repository](https://github.com/opulo-inc/lumenpnp)

[Tiếng Việt (VN)](#language-vi)
