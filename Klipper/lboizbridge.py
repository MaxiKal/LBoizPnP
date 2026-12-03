import asyncio
import websockets
import json

MOONRAKER_WS = "ws://127.0.0.1:7125/websocket"
OPENPNP_LISTEN_PORT = 25001

class KlipperBridge:
    def __init__(self):
        self.pos = {'x': 0.0, 'y': 0.0, 'z': 0.0, 'a': 0.0, 'b': 0.0}
        self.ws = None
        self.openpnp_writer = None
        self.req_id = 1
        self.pending_requests = {} 
        self.is_calibrating = False

    async def connect_moonraker(self):
        while True:
            try:
                async with websockets.connect(MOONRAKER_WS) as ws:
                    self.ws = ws
                    # Đăng ký nhận toolhead position
                    sub_msg = {
                        "jsonrpc": "2.0",
                        "method": "printer.objects.subscribe",
                        "params": {
                            "objects": {
                                "toolhead": ["position"]
                            }
                        },
                        "id": self.req_id
                    }
                    await ws.send(json.dumps(sub_msg))
                    
                    async for msg in ws:
                        data = json.loads(msg)
                        method = data.get("method")
                        
                        # Mở khóa các lệnh chờ phản hồi
                        if "id" in data and data["id"] in self.pending_requests:
                            future = self.pending_requests.pop(data["id"])
                            if not future.done():
                                future.set_result(data)
                                
                        # Bắt cập nhật vị trí toolhead
                        if method == "notify_status_update":
                            try:
                                status = data.get("params", [{}])[0]
                                if "toolhead" in status and "position" in status["toolhead"]:
                                    p = status["toolhead"]["position"]
                                    if len(p) > 0: self.pos['x'] = p[0]
                                    if len(p) > 1: self.pos['y'] = p[1]
                                    if len(p) > 2: self.pos['z'] = p[2]
                            except Exception:
                                pass
                                
                        # Đẩy console/log về OpenPnP
                        elif method == "notify_gcode_response":
                            if self.openpnp_writer and not self.openpnp_writer.is_closing():
                                for line in data.get("params", []):
                                    self.openpnp_writer.write(f"{line}\n".encode('utf-8'))
                                await self.openpnp_writer.drain()
                                
            except Exception as e:
                print(f"Mất kết nối Moonraker: {e}. Đang thử lại...")
                self.ws = None
                await asyncio.sleep(2)

    async def send_gcode(self, cmd, wait=False):
        if not self.ws:
            return
        self.req_id += 1
        payload = {
            "jsonrpc": "2.0",
            "method": "printer.gcode.script",
            "params": {"script": cmd},
            "id": self.req_id
        }
        
        if wait:
            loop = asyncio.get_running_loop()
            future = loop.create_future()
            self.pending_requests[self.req_id] = future
            await self.ws.send(json.dumps(payload))
            try:
                await asyncio.wait_for(future, timeout=30.0)
            except asyncio.TimeoutError:
                self.pending_requests.pop(self.req_id, None)
        else:
            await self.ws.send(json.dumps(payload))

bridge = KlipperBridge()

async def handle_openpnp(reader, writer):
    bridge.openpnp_writer = writer
    # Gửi chuỗi chào mừng kèm "ok" để OpenPnP xác nhận kết nối
    writer.write("ok OpenPnP-Klipper-Bridge\n".encode('utf-8'))
    await writer.drain()

    try:
        while True:
            line = await reader.readline()
            if not line:
                break
            cmd = line.decode('utf-8', errors='ignore').strip()
            if not cmd:
                continue

            # Bóc tách và cập nhật vị trí A/B giả lập ngay trong Python khi có G1/G92
            if cmd.startswith("G1") or cmd.startswith("G0") or cmd.startswith("G92"):
                for part in cmd.split():
                    if part.startswith("A") and len(part) > 1:
                        try: bridge.pos['a'] = float(part[1:])
                        except ValueError: pass
                    elif part.startswith("B") and len(part) > 1:
                        try: bridge.pos['b'] = float(part[1:])
                        except ValueError: pass

            # 1. Lệnh đọc tọa độ M114
            if cmd.startswith("M114"):
                p = bridge.pos
                resp = f"X:{p['x']:.4f} Y:{p['y']:.4f} Z:{p['z']:.4f} A:{p['a']:.4f} B:{p['b']:.4f}\nok\n"
                writer.write(resp.encode('utf-8'))

            # 2. Lệnh bẫy tốc độ M220
            elif cmd.startswith("M220"):
                bridge.is_calibrating = ("S100" not in cmd)
                await bridge.send_gcode(cmd, wait=False)
                writer.write("ok\n".encode('utf-8'))

            # 3. Homing G28 và M400
            elif cmd.startswith("G28") or "M400" in cmd:
                if cmd.startswith("G28") and "M400" not in cmd:
                    cmd += "\nM400"
                await bridge.send_gcode(cmd, wait=True)
                writer.write("ok\n".encode('utf-8'))

            # 4. Di chuyển G0 / G1
            elif cmd.startswith("G0") or cmd.startswith("G1"):
                if bridge.is_calibrating:
                    await bridge.send_gcode(cmd + "\nM400", wait=True)
                else:
                    await bridge.send_gcode(cmd, wait=False)
                writer.write("ok\n".encode('utf-8'))

            # 5. Các lệnh khác (G21, G90, M84, M42...)
            else:
                await bridge.send_gcode(cmd, wait=False)
                writer.write("ok\n".encode('utf-8'))

            await writer.drain()

    except Exception as e:
        print(f"Phiên kết nối OpenPnP đóng do: {e}")
    finally:
        bridge.openpnp_writer = None
        try:
            writer.close()
            await writer.wait_closed()
        except Exception:
            pass

async def main():
    asyncio.create_task(bridge.connect_moonraker())
    server = await asyncio.start_server(
        handle_openpnp, 
        '0.0.0.0', 
        OPENPNP_LISTEN_PORT, 
        reuse_address=True
    )
    print(f"Bridge sẵn sàng tại Port {OPENPNP_LISTEN_PORT}...")
    async with server:
        await server.serve_forever()

if __name__ == '__main__':
    asyncio.run(main())
