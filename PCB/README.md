# Mainboard LBoizPnP

<p><strong>Tiếng Việt (VN)</strong> · <a href="./README.en.md">English (EN)</a></p>

![Mainboard](images/LPC1769_LBoizPnP_v1.2.png)

## Giới thiệu

Mainboard LBoizPnP là board điều khiển do dự án tự phát triển trên KiCad cho máy gắp đặt linh kiện SMT. Vi điều khiển **NXP LPC1769** chạy firmware Klipper và kết nối với máy chủ qua USB Type-B. Board điều khiển sáu kênh động cơ bước, nhận tín hiệu từ công tắc hành trình và cảm biến, đồng thời đóng ngắt bơm chân không, van điện từ, quạt và đèn.

## Chức năng trên board

| Nhóm | Cổng và chức năng |
| --- | --- |
| **Nguồn và Select DC** | **DC IN** nhận nguồn 12–24 V DC qua cầu chì. **Select DC** chọn nguồn 5 V cho mạch logic từ USB hoặc bộ nguồn trên board. |
| **Động cơ bước** | Sáu đế **TMC2209** điều khiển các trục **X, Y0, Y1, Z, A, B**. Mỗi đế có một đầu nối động cơ 4 chân tương ứng. |
| **Công tắc hành trình** | **X-STOP, Y-STOP và Z-STOP** đưa tín hiệu về LPC1769 để Klipper xác định điểm gốc và giới hạn hành trình của các trục. |
| **Cảm biến** | **SENSOR0** và **SENSOR1** nhận tín hiệu từ các cảm biến ngoài. |
| **Bơm, van và SEL PIN** | Bốn ngõ ra điều khiển hai bơm chân không và hai van điện từ. Mỗi ngõ có **SEL PIN** để chọn nguồn tải **5 V hoặc 24 V**. |
| **Quạt và đèn** | **FAN0** điều khiển quạt. **LED_UP** và **LED_DOWN** điều khiển đèn camera trên và dưới. **LED_SYS** điều khiển đèn hệ thống. |
| **USB và nạp firmware** | **USB Type-B** kết nối với máy chủ Klipper. **UART** dùng khi nạp bootloader. Nút **BOOT** dùng để vào chế độ ISP và **RESET** khởi động lại MCU. |

## Sơ đồ cổng I/O trên board

[![Sơ đồ mặt linh kiện LBoizPnP với vị trí cổng động cơ, chân không, cảm biến, đèn, nguồn và USB](./images/LBoizPnP_PCB_IO.vi.png)](./images/LBoizPnP_PCB_IO.vi.png)

## 📁 Cấu trúc thư mục & File thiết kế (Release Files)

| File             | Chức năng & Mục đích sử dụng                                                                                                                           |
|:---------------- |:------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Schematic**    | **Sơ đồ nguyên lý:** Dùng để tra cứu mạch, kiểm tra logic kết nối và debug tín hiệu điện.                                                              |
| **BlockDiagram** | **Sơ đồ khối:** Hiển thị tổng quan luồng điện áp và kiến trúc giao tiếp của các phân hệ trên board.                                                       |
| [**Sơ đồ I/O · Draw.io**](./LBoizPnP_PCB_IO.drawio) | Bản có thể chỉnh sửa của sơ đồ cổng I/O trên board. |
| **Gerber**       | **File sản xuất PCB:** Gói gọn toàn bộ các lớp mạch (Đồng, lụa, mặt nạ hàn). Nén sẵn để upload trực tiếp lên JLCPCB, PCBWay...                         |
| **BOM**          | **Danh sách linh kiện (Bill of Materials):** Đã được chuẩn hóa định dạng, chứa cột MPN và Số lượng, sẵn sàng nạp vào công cụ BOM Tool của LCSC/JLCPCB. |
| **AssemblyTop**  | **Bản vẽ lắp ráp (Mặt Top):** Sơ đồ linh kiện loại bỏ các thông số Value thừa, giúp định vị nhanh chân cắm và chiều linh kiện khi hàn tay.             |
| **DrillMap**     | **Bản đồ mũi khoan:** Bảng mô tả chi tiết đường kính và tọa độ các lỗ xuyên hole/via trên mạch.                                                        |
| **3DPCB**        | **Mô hình 3D (STEP):** Board hoàn chỉnh dạng 3D khối đặc, dùng để import vào SolidWorks/Fusion360 khi thiết kế vỏ hộp bảo vệ.                        |
