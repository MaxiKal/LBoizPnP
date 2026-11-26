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
  <a href="#contributing">Đóng góp</a>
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

![Sơ đồ điều khiển. Camera trên và dưới gửi ảnh về OpenPnP. Lệnh đi từ OpenPnP qua máy chủ Klipper đến mainboard LPC1769 để điều khiển động cơ, bơm, van và đèn.](./Images/LBoizPnP_Control_Architecture.vi.png)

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

<a name="contributing"></a>

## Đóng góp

Bạn có thể báo lỗi hoặc đề xuất cải tiến cho phần cứng, firmware, cấu hình OpenPnP và tài liệu. Khi báo lỗi, hãy ghi phiên bản board hoặc bộ cấu hình đang dùng và các bước để tái hiện. Khi gửi pull request, hãy mô tả thay đổi và cách bạn đã kiểm tra.

### Phần mềm sử dụng

| Phần mềm | Vai trò trong LBoizPnP |
| --- | --- |
| **KiCad** | Thiết kế sơ đồ nguyên lý, layout và file gia công mainboard LPC1769. [Tài liệu mainboard](./PCB/README.md) |
| **Shapr3D** | Dựng mô hình 3D cho khung và các chi tiết cơ khí. [File CAD và STL](./3D/STLs) |
| **Bambu Studio** | Sắp xếp chi tiết trên bàn in và lưu thông số in. [Project in `Frame.3mf`](./3D/STLs/Frame.3mf) |
| **OpenPnP** | Quản lý công việc gắp đặt, hiệu chuẩn camera và xử lý ảnh. [Cấu hình máy và pipeline](./OpenPnP/README.md) |
| **KIAUH** | Cài Klipper, Moonraker và Mainsail trên máy chủ Linux. [Hướng dẫn cài đặt](./Bootloader_Firmware/README.md) |
| **Klipper** | Điều khiển chuyển động và các ngõ vào, ngõ ra qua MCU LPC1769. [Cấu hình Klipper](./Klipper/README.md) |
| **Moonraker và LBoizBridge** | Chuyển lệnh G-code từ OpenPnP tới Klipper qua TCP và WebSocket. [Mã nguồn LBoizBridge](./Klipper/lboizbridge.py) |
| **Mainsail** | Giao diện web để xem trạng thái Klipper và quản lý tệp cấu hình. [Ví dụ cấu hình](./Klipper/2026-09-18/mainsail.cfg) |
| **Katapult** | Bootloader dùng để nạp firmware Klipper cho LPC1769. [Hướng dẫn nạp](./Bootloader_Firmware/README.md) |

## Ghi công

Cảm ơn Opulo và cộng đồng LumenPnP đã công bố thiết kế làm nền tảng cho LBoizPnP. [Kho nguồn LumenPnP](https://github.com/opulo-inc/lumenpnp)
