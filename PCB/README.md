# Mainboard LBoizPnP

<p><strong>Tiếng Việt (VN)</strong> · <a href="./README.en.md">English (EN)</a></p>

![Mainboard](images/LPC1769_LBoizPnP_v1.2.png)

## Giới thiệu

Mainboard LBoizPnP là board điều khiển do dự án tự phát triển trên KiCad cho máy gắp đặt linh kiện SMT. Vi điều khiển **NXP LPC1769** chạy firmware Klipper và kết nối với máy chủ qua USB Type-B. Board điều khiển sáu kênh động cơ bước, nhận tín hiệu từ công tắc hành trình và cảm biến, đồng thời đóng ngắt bơm chân không, van điện từ, quạt và đèn.

## Chức năng trên board

| Nhóm | Cổng và chức năng |
| --- | --- |
| **Nguồn và Select DC** | **DC IN (J1)** nhận nguồn 12–24 V DC qua cầu chì F1. **Select DC (J2)** chọn nguồn 5 V cho mạch logic từ USB hoặc bộ nguồn trên board. |
| **Động cơ bước** | Sáu đế **TMC2209** điều khiển các trục **X, Y0, Y1, Z, C0, C1**. Mỗi đế có một đầu nối động cơ 4 chân tương ứng. **Y1** dùng cổng J23 và đế J22. **C1** dùng cổng J25 và đế J24. |
| **Công tắc hành trình** | **X-STOP, Y-STOP và Z-STOP** đưa tín hiệu về LPC1769 để Klipper xác định điểm gốc và giới hạn hành trình của các trục. |
| **Cảm biến** | **SENSOR0 (J8)** và **SENSOR1 (J7)** nhận tín hiệu cảm biến ngoài, tương ứng với GPIO `P2.11` và `P2.13` trên MCU. |
| **Bơm và van** | Bốn ngõ **J10–J13** cấp điện cho hai bơm chân không và hai van điện từ. Nguồn tải được chọn riêng qua jumper **J30–J33**. |
| **Quạt và đèn** | **FAN0** điều khiển quạt. **LED_UP** và **LED_DOWN** điều khiển đèn camera trên và dưới. **LED_SYS** điều khiển đèn hệ thống. |
| **USB và nạp firmware** | **USB Type-B** kết nối với máy chủ Klipper. **UART (J9)** dùng khi nạp bootloader. Nút **BOOT** dùng để vào chế độ ISP và **RESET** khởi động lại MCU. |

### Chi tiết tín hiệu

- **Đế TMC2209** dùng chân 7 (STEP), 8 (DIR), 1 (EN) và 4 (UART qua M3). Chân 10 cấp 3,3 V logic, chân 16 cấp nguồn động cơ và chân 9, 15 là GND. Chân 11–14 ra động cơ theo thứ tự **1B, 1A, 2A, 2B**.
- **Bơm và van** được điều khiển qua mạch đóng ngắt. **J10** là van 0 (`P1.24`), **J11** là bơm 0 (`P1.26`), **J12** là van 1 (`P2.0`) và **J13** là bơm 1 (`P2.1`).

Tra thứ tự chân và cực tính trong [project KiCad](./Mainboard/LBoizPnP_ProjectKiCAD.zip) trước khi đấu nối.

## Sơ đồ cổng I/O trên board

[![Sơ đồ mặt linh kiện LBoizPnP với vị trí cổng động cơ, chân không, cảm biến, đèn, nguồn và USB](./images/LBoizPnP_PCB_IO.vi.png)](./images/LBoizPnP_PCB_IO.vi.png)

[Mở tệp sơ đồ để chỉnh sửa bằng Draw.io](./LBoizPnP_PCB_IO.drawio)

## 📁 Cấu trúc thư mục & File thiết kế (Release Files)

| File             | Chức năng & Mục đích sử dụng                                                                                                                           |
|:---------------- |:------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Schematic**    | **Sơ đồ nguyên lý:** Dùng để tra cứu mạch, kiểm tra logic kết nối và debug tín hiệu điện.                                                              |
| **BlockDiagram** | **Sơ đồ khối:** Hiển thị tổng quan luồng điện áp và kiến trúc giao tiếp của các phân hệ trên board.                                                       |
| **Gerber**       | **File sản xuất PCB:** Gói gọn toàn bộ các lớp mạch (Đồng, lụa, mặt nạ hàn). Nén sẵn để upload trực tiếp lên JLCPCB, PCBWay...                         |
| **BOM**          | **Danh sách linh kiện (Bill of Materials):** Đã được chuẩn hóa định dạng, chứa cột MPN và Số lượng, sẵn sàng nạp vào công cụ BOM Tool của LCSC/JLCPCB. |
| **AssemblyTop**  | **Bản vẽ lắp ráp (Mặt Top):** Sơ đồ linh kiện loại bỏ các thông số Value thừa, giúp định vị nhanh chân cắm và chiều linh kiện khi hàn tay.             |
| **DrillMap**     | **Bản đồ mũi khoan:** Bảng mô tả chi tiết đường kính và tọa độ các lỗ xuyên hole/via trên mạch.                                                        |
| **3DPCB**        | **Mô hình 3D (STEP):** Board hoàn chỉnh dạng 3D khối đặc, dùng để import vào SolidWorks/Fusion360 khi thiết kế vỏ hộp bảo vệ.                        |
