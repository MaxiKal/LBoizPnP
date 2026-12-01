<p align="center">
  <img src="./Images/LBoizPnP_Logo.png" alt="Logo LBoizPnP" width="128">
</p>

<h1 align="center">LBoizPnP</h1>

<p align="center"><a href="./README.md"><strong>Tiếng Việt (VN)</strong></a> · <a href="./README.en.md">English (EN)</a></p>

<p align="center">
  <strong>Máy gắp đặt linh kiện SMT phát triển từ LumenPnP</strong><br>
  LBoizPnP là bản tùy biến từ dự án <a href="https://github.com/opulo-inc/lumenpnp">LumenPnP của Opulo</a>, với bộ khung chân riêng, đầu hút Juki và mainboard tự phát triển dựa trên LPC1769.
  <br>Phần mềm điều khiển gắp đặt là <a href="./OpenPnP">OpenPnP</a> hoặc phần mềm tương đương có thể tích hợp với Klipper.
</p>

<p align="center">
  <img src="./Images/LBoizPnP.png" alt="Phối cảnh 3D của máy LBoizPnP, thể hiện bộ khung chân và cụm đầu hút trên dầm trục X" width="1000">
</p>

<p align="center">
  <a href="#hardware">Phần cứng</a> ·
  <a href="#architecture">Kiến trúc</a> ·
  <a href="#getting-started">Bắt đầu</a> ·
  <a href="#resources">Tài liệu thiết kế</a> ·
  <a href="#status">Tiến độ</a> ·
  <a href="#credits">Ghi công</a>
</p>

<a name="hardware"></a>

## Những điểm thay đổi so với LumenPnP

| Hạng mục | Thiết kế trên LBoizPnP |
| --- | --- |
| **Mainboard LPC1769** | Board điều khiển tự phát triển trên KiCad, có các ngõ kết nối động cơ, công tắc hành trình, cảm biến, bơm, van và đèn camera. [Tài liệu mainboard](./PCB/README.md) |
| **Firmware Klipper** | Dùng Klipper để điều khiển chuyển động và tích hợp với OpenPnP qua LBoizBridge và Moonraker. [Cấu hình Klipper](./Klipper/README.md) |
| **Driver TMC2209 rời** | Driver bước cắm trên đế riêng và giao tiếp với MCU qua UART, thuận tiện khi thay thế. |
| **Khung desktop nhỏ gọn** | Khung nhôm định hình với bộ chân trước và sau thiết kế riêng, chiếm ít diện tích bàn hơn LumenPnP. [Mô hình khung và chi tiết in 3D](./3D/STLs) |
| **Cơ cấu căng đai** | Thiết kế lại cụm căng và kẹp đai để điều chỉnh độ căng khi lắp và bảo trì. [Chi tiết căng đai](./3D/STLs/BeltTension_x3.stl) |
| **Đầu hút Juki** | Cụm đầu gắp dùng nozzle Juki. Bơm chân không và van điện từ điều khiển thao tác hút và nhả linh kiện. |
| **Chiếu sáng bằng LED dây COB** | Dùng LED dây dạng COB cho cụm chiếu sáng camera, tạo dải sáng liên tục ở vùng quan sát. |
| **Cảm biến áp suất chân không** | Dùng cảm biến áp suất để xác nhận đầu hút đã đạt ngưỡng chân không khi gắp linh kiện, giúp kiểm tra thao tác gắp chính xác hơn. |

<p align="center">
  <img src="./PCB/images/LPC1769_LBoizPnP_v1.2.png" alt="Phối cảnh mặt trên mainboard LBoizPnP v1.2, với MCU LPC1769 và các khe driver động cơ" width="800">
</p>

<a name="architecture"></a>

## Kiến trúc điều khiển

![Control architecture: cameras, OpenPnP, LBoizBridge, Klipper host, LPC1769 mainboard, feedback inputs, motion and auxiliary outputs.](./Images/LBoizPnP_Control_Architecture.png)

[Chỉnh sửa sơ đồ bằng Draw.io](./Images/LBoizPnP_Control_Architecture.drawio)

OpenPnP gửi G-code qua TCP đến **LBoizBridge**. Bridge chuyển lệnh qua WebSocket đến **Moonraker**, rồi Klipper xử lý chuyển động. Mainboard đọc tín hiệu từ các công tắc hành trình.

Có thể dùng phần mềm gắp đặt tương đương nếu giao tiếp được với Klipper. [Hướng dẫn cấu hình](./Klipper/README.md)

<a name="getting-started"></a>

## Bắt đầu

### 1. Lắp đặt khung cơ khí

1. In 3D các chi tiết theo [bộ file STL](./3D/STLs) hoặc mở [`Frame.3mf`](./3D/STLs/Frame.3mf) trong phần mềm slicer để dùng các thông số in đã cài sẵn. Kiểm tra cấu hình máy in và vật liệu trước khi in. Khuyến nghị dùng nhựa **PETG hoặc ABS**.
2. Lắp khung và cụm trục, gắn đầu hút Juki, camera trên/dưới và gá đèn. Trước khi cấp nguồn, kiểm tra độ vuông của khung, độ căng đai và hành trình tự do của các trục.

### 2. Kết nối mainboard

1. Ngắt nguồn. Dùng [sơ đồ cổng I/O và tài liệu mainboard](./PCB/README.md) để đối chiếu phiên bản board, chiều cắm driver TMC2209, đầu nối động cơ và công tắc hành trình.
2. Đấu bơm, van, đèn và cảm biến theo sơ đồ của board. Kiểm tra cực tính DC IN, mức nguồn đã chọn cho tải chân không và dây nối giữa mainboard với máy chủ trước khi cấp nguồn.

### 3. Nạp bootloader và cấu hình firmware

1. Chọn **Cách 2: Chỉ dùng Linux (lpc21isp)** trong [hướng dẫn nạp LPC1769](./Bootloader_Firmware/README.md). Dùng mạch nạp FT232RL và làm theo trình tự **DFU bootloader → Katapult → Klipper**.
2. Cài Klipper và Moonraker theo mục KIAUH trong hướng dẫn nạp, rồi cài [LBoizBridge](./Klipper/README.md). Chọn bộ cấu hình phù hợp trong [thư mục Klipper](./Klipper). Kiểm tra `printer.cfg`, `macro.pnp.cfg` và các file được gọi bằng `[include …]`. Chỉnh `[mcu]` theo cổng **USB hoặc UART** mà firmware đang dùng.
3. Xác nhận Klipper kết nối được với MCU và LBoizBridge đã chạy trước khi mở OpenPnP.

### 4. Cấu hình OpenPnP

1. Thoát OpenPnP và sao lưu thư mục cấu hình hiện tại. Đường dẫn mặc định của OpenPnP 2 theo hệ điều hành
   - **Windows** `C:\Users\your_username\.openpnp2\`
   - **Linux** `/home/your_username/.openpnp2`
2. Chọn một [bản lưu OpenPnP](./OpenPnP) phù hợp. Dùng cùng một bộ `machine.xml`, `vision-settings.xml`, `parts.xml` và `packages.xml`. Chép thêm `boards.xml` và `panels.xml` nếu cần dữ liệu board hoặc panel đi kèm.
3. Mở lại OpenPnP. Trong cấu hình TCP của driver, dùng **IP local `127.0.0.1`** và **cổng `25001`** khi OpenPnP và LBoizBridge chạy cùng máy chủ Klipper. Nếu OpenPnP chạy trên máy khác, dùng IP nội mạng của máy chạy LBoizBridge. Chọn lại camera trên/dưới theo thiết bị trên máy và xem [pipeline thị giác mẫu](./OpenPnP/README.md).

### 5. Hiệu chuẩn và chạy thử

1. Kiểm tra tín hiệu từng công tắc hành trình và chiều di chuyển ở tốc độ thấp trước khi chạy `Home All`. Thử riêng camera, đèn, bơm và van.
2. Dùng **Issues & Solutions** để hiệu chuẩn camera, đầu hút và tọa độ gắp đặt. Chạy khô một chu trình, sau đó thử gắp và đặt một linh kiện để kiểm tra kết quả. [Hướng dẫn hiệu chuẩn OpenPnP](https://github.com/openpnp/openpnp/wiki/Setup-and-Calibration)

<a name="resources"></a>

## Tài liệu thiết kế và cấu hình

| Tài liệu | Nội dung |
| --- | --- |
| [CAD · STL và 3MF](./3D/STLs) | Mô hình 3D của cụm khung, chân máy, gá camera và các chi tiết lắp ráp. |
| [Mainboard](./PCB/README.md) | Giới thiệu bo điều khiển. Gói thiết kế được lưu theo ngày trong [PCB/Mainboard](./PCB/Mainboard). |
| [BOM mainboard · 2026-09-20](./PCB/Mainboard/FAB_2026-09-20/BOM) | Ví dụ về bộ danh sách linh kiện đi kèm một gói gia công. Khi đặt linh kiện, dùng BOM trong cùng gói với bo mạch đã chọn. |
| [Firmware · LPC1769](./Bootloader_Firmware/README.md) | Hướng dẫn nạp DFU bootloader, Katapult và firmware Klipper. |
| [Klipper · Bridge và cấu hình](./Klipper/README.md) | Cài LBoizBridge và cấu hình các tệp `printer.cfg`, `macro.pnp.cfg`. |
| [OpenPnP · Cấu hình máy](./OpenPnP) | Các bản lưu theo ngày gồm `machine.xml`, `vision-settings.xml`, `parts.xml`, `packages.xml`, `boards.xml` và `panels.xml`. Xem [bộ cấu hình ngày 6-11-2026](./OpenPnP/6-11-2026-openpnp) và [pipeline thị giác mẫu](./OpenPnP/README.md). |

<a name="status"></a>

## Tiến độ dự án

Bảng dưới đây tóm tắt tiến độ hiện tại của các phân hệ.

| Phân hệ | Trạng thái ghi nhận |
| --- | --- |
| Cơ khí | Đã lắp ráp khung máy và cụm trục. |
| Tích hợp phần mềm | Đã thiết lập giao tiếp giữa OpenPnP và Klipper. |
| Mainboard LPC1769 | Có hồ sơ thiết kế và các gói gia công theo ngày. |
| Chuyển động | Đã hoàn thiện cấu hình chuyển động các trục và kiểm tra vận hành, gồm chiều di chuyển, homing và độ lặp lại. |
| Thị giác máy | Đã tích hợp hệ thống camera và các pipeline thị giác trong OpenPnP để nhận diện linh kiện, fiducial và hỗ trợ hiệu chuẩn. |
| Feeder bán tự động | Đang triển khai. |
| Hệ thống đổi nozzle | Đang triển khai. |

<p align="center">
  <img src="./Images/PassiveFeeder.png" alt="Phối cảnh thiết kế feeder bán tự động PassiveFeeder" width="700">
  <br><em>PassiveFeeder dựa trên thiết kế của <a href="https://github.com/opulo-inc/lumenpnp">LumenPnP</a>, được tùy chỉnh cho hệ thống LBoizPnP.</em>
</p>

<a name="credits"></a>

## Ghi công

LBoizPnP cảm ơn các nhóm phát triển và cộng đồng đã công bố thiết kế, xây dựng phần mềm và duy trì những công cụ mà dự án sử dụng.

- **Opulo và cộng đồng LumenPnP** đã công bố thiết kế máy gắp đặt làm nền tảng cho LBoizPnP. [LumenPnP](https://github.com/opulo-inc/lumenpnp)
- **Nhóm KiCad và Shapr3D** phát triển các công cụ dùng để thiết kế mainboard và dựng mô hình cơ khí. [KiCad](https://www.kicad.org/) · [Shapr3D](https://www.shapr3d.com/)
- **Nhóm phát triển và cộng đồng OpenPnP** xây dựng phần mềm gắp đặt, xử lý ảnh và hiệu chuẩn camera cho máy. [OpenPnP](https://github.com/openpnp/openpnp)
- Cảm ơn các nhóm phát triển công cụ điều khiển máy và quản lý firmware. [Klipper](https://github.com/Klipper3d/klipper) · [Moonraker](https://github.com/Arksine/moonraker) · [Katapult](https://github.com/Arksine/katapult) · [KIAUH](https://github.com/dw-0/kiauh) · [Mainsail](https://github.com/mainsail-crew/mainsail)
