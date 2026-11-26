<h1 align="center">LBoizPnP</h1>

<p align="center"><a href="./README.md"><strong>Tiếng Việt (VN)</strong></a> · <a href="./README.en.md">English (EN)</a></p>

<p align="center">
  <strong>Máy gắp đặt linh kiện SMT phát triển từ LumenPnP</strong><br>
  LBoizPnP là bản tùy biến từ dự án <a href="https://github.com/opulo-inc/lumenpnp">LumenPnP của Opulo</a>, với bộ khung chân riêng, đầu hút Juki và mainboard tự phát triển dựa trên LPC1769.
  <br>Phần mềm điều khiển gắp đặt là <a href="./OpenPnP">OpenPnP</a> hoặc phần mềm tương đương có thể tích hợp với Klipper.
</p>

<p align="center">
  <img src="./Images/LBoizPnP.png" alt="Phối cảnh 3D của máy LBoizPnP, thể hiện bộ khung chân và cụm đầu hút trên dầm trục X" width="860">
</p>

<p align="center">
  <a href="#hardware">Phần cứng</a> ·
  <a href="#architecture">Kiến trúc</a> ·
  <a href="#resources">Tài liệu thiết kế</a> ·
  <a href="#status">Tiến độ</a>
</p>

<a name="hardware"></a>

## Những điểm thay đổi so với LumenPnP

| Hạng mục | Thiết kế trên LBoizPnP |
| --- | --- |
| **Bộ khung chân** | Dùng bộ chân trước và sau theo thiết kế riêng, kết hợp với khung nhôm định hình. [Xem mô hình khung và các chi tiết in 3D](./3D/STLs). |
| **Đầu hút Juki** | Cụm đầu gắp dùng nozzle Juki. Bơm chân không và van điện từ điều khiển thao tác hút và nhả linh kiện. |
| **Mainboard LPC1769** | Bo mạch điều khiển tự phát triển trên KiCad, dùng MCU LPC1769, hỗ trợ driver bước TMC2209 qua UART và có ngõ điều khiển bơm, van, đèn camera. [Xem tài liệu mainboard](./PCB/README.md). |

<p align="center">
  <img src="./PCB/images/LPC1769_LBoizPnP_v1.2.png" alt="Phối cảnh mặt trên mainboard LBoizPnP v1.2, với MCU LPC1769 và các khe driver động cơ" width="540">
</p>

<a name="architecture"></a>

## Kiến trúc điều khiển

> **Lệnh gắp đặt**
>
> **OpenPnP** → **LBoizBridge** → **Moonraker / Klipper** → **Mainboard LPC1769**

| Tín hiệu | Vai trò |
| --- | --- |
| 📷 **Hình ảnh** | Camera trên và dưới gửi ảnh về OpenPnP để xác định và căn chỉnh vị trí linh kiện. |
| ⚙️ **Điều khiển máy** | Mainboard nhận lệnh từ Klipper để điều khiển động cơ, bơm, van và đèn camera. Công tắc hành trình gửi tín hiệu về mainboard. |

OpenPnP gửi G-code qua TCP đến LBoizBridge. Bridge chuyển lệnh qua WebSocket đến Moonraker để Klipper xử lý. Có thể dùng phần mềm gắp đặt tương đương nếu giao tiếp được với Klipper. [Hướng dẫn cấu hình](./Klipper/README.md)

<a name="resources"></a>

## Tài liệu thiết kế và cấu hình

| Tài liệu | Nội dung |
| --- | --- |
| [CAD · STL và 3MF](./3D/STLs) | Mô hình 3D của cụm khung, chân máy, gá camera và các chi tiết lắp ráp. |
| [Mainboard](./PCB/README.md) | Giới thiệu bo điều khiển. Gói thiết kế được lưu theo ngày trong [PCB/Mainboard](./PCB/Mainboard). |
| [BOM mainboard · 2026-09-20](./PCB/Mainboard/FAB_2026-09-20/BOM) | Ví dụ về bộ danh sách linh kiện đi kèm một gói gia công. Khi đặt linh kiện, dùng BOM trong cùng gói với bo mạch đã chọn. |
| [Firmware · LPC1769](./Bootloader_Firmware/README.md) | Hướng dẫn nạp DFU bootloader, Katapult và firmware Klipper. |
| [Klipper · Bridge và cấu hình](./Klipper/README.md) | Cài LBoizBridge và cấu hình các tệp `printer.cfg`, `macro.pnp.cfg`. |
| [OpenPnP · Cấu hình máy](./OpenPnP) | Các bản lưu cấu hình theo ngày và [pipeline thị giác mẫu](./OpenPnP/README.md). |

<a name="status"></a>

## Tiến độ theo hồ sơ dự án

Bảng này tóm tắt trạng thái trong tài liệu gốc. Tra các bản lưu theo ngày ở trên để xem hồ sơ thiết kế và cấu hình tương ứng.

| Phân hệ | Trạng thái ghi nhận |
| --- | --- |
| Cơ khí | Đã lắp ráp khung máy và cụm trục. |
| Tích hợp phần mềm | Đã thiết lập giao tiếp giữa OpenPnP và Klipper. |
| Mainboard LPC1769 | Có hồ sơ thiết kế và các gói gia công theo ngày. |
| Chuyển động | Đang tinh chỉnh thông số trục và kiểm tra độ lặp lại. |
| Thị giác máy | Có pipeline mẫu cho camera dưới và fiducial. Đang tích hợp hệ thống camera. |
| Feeder tự động | Chưa triển khai theo trạng thái ghi nhận trong tài liệu gốc. |

## Ghi công

Cảm ơn Opulo và cộng đồng LumenPnP đã công bố thiết kế làm nền tảng cho LBoizPnP. [Kho nguồn LumenPnP](https://github.com/opulo-inc/lumenpnp)
