import asyncio
import json
import socket
import websockets

MOONRAKER_WS = "ws://127.0.0.1:7125/websocket"
OPENPNP_LISTEN_PORT = 25001

OK_BYTES = b"ok\n"
WELCOME_BYTES = b"ok OpenPnP-Klipper-Bridge\n"


def _set_nodelay(transport):
    if not transport:
        return
    sock = transport.get_extra_info("socket")
    if sock is not None:
        try:
            sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        except OSError:
            pass


class KlipperBridge:
    def __init__(self):
        self.ws = None
        self.openpnp_writer = None
        self.req_id = 0
        self.pending = {}

    async def connect_moonraker(self):
        while True:
            try:
                async with websockets.connect(MOONRAKER_WS, compression=None) as ws:
                    self.ws = ws
                    _set_nodelay(getattr(ws, "transport", None))
                    print("Đã kết nối Moonraker WebSocket.")

                    async for msg in ws:
                        data = json.loads(msg)
                        rid = data.get("id")
                        if rid is not None:
                            fut = self.pending.pop(rid, None)
                            if fut is not None and not fut.done():
                                fut.set_result(data)
                            continue

                        if data.get("method") == "notify_gcode_response":
                            writer = self.openpnp_writer
                            lines = data.get("params")
                            if lines and writer and not writer.is_closing():
                                # Bỏ tiền tố "// " mặc định của [respond] để OpenPnP regex khớp chuẩn (M114, M43...)
                                cleaned = [ln[3:] if ln.startswith("// ") else ln for ln in lines]
                                writer.write(("\n".join(cleaned) + "\n").encode("utf-8"))
                                await writer.drain()

            except Exception as e:
                print(f"Mất kết nối Moonraker: {e}. Đang thử lại...")
                self.ws = None
                err_payload = {"error": {"message": f"Moonraker disconnected: {e}"}}
                for fut in self.pending.values():
                    if not fut.done():
                        fut.set_result(err_payload)
                self.pending.clear()
                await asyncio.sleep(2)

    async def send_gcode(self, cmd, timeout=30.0):
        """Gửi G-code qua JSON-RPC và luôn chờ phản hồi ok thực từ Klipper."""
        ws = self.ws
        if ws is None:
            return "error: Moonraker not connected"

        self.req_id += 1
        rid = self.req_id
        fut = asyncio.get_running_loop().create_future()
        self.pending[rid] = fut

        try:
            await ws.send(json.dumps(
                {
                    "jsonrpc": "2.0",
                    "method": "printer.gcode.script",
                    "params": {"script": cmd},
                    "id": rid,
                },
                separators=(",", ":"),
            ))
            data = await asyncio.wait_for(fut, timeout=timeout)
        except Exception as e:
            self.pending.pop(rid, None)
            return f"error: {type(e).__name__}: {e}"

        err = data.get("error")
        if err is not None:
            msg = err.get("message", str(err)) if isinstance(err, dict) else str(err)
            return f"error: {msg}"

        res = data.get("result")
        return "ok" if res == "ok" else f"error: Unexpected Klipper response: {res}"


bridge = KlipperBridge()


async def handle_openpnp(reader, writer):
    _set_nodelay(writer.transport)
    bridge.openpnp_writer = writer
    writer.write(WELCOME_BYTES)
    await writer.drain()

    try:
        while line := await reader.readline():
            cmd = line.decode("utf-8", errors="ignore").strip()
            if not cmd:
                continue

            # Các lệnh có chờ hoàn tất chuyển động (M400 bên trong macro hoặc G28) dùng timeout 60s
            timeout = 60.0 if (cmd.startswith(("G28", "M114", "M84")) or "M400" in cmd) else 30.0
            resp = await bridge.send_gcode(cmd, timeout=timeout)
            writer.write(OK_BYTES if resp == "ok" else f"{resp}\n".encode("utf-8"))
            await writer.drain()

    except Exception as e:
        print(f"Phiên kết nối OpenPnP đóng do: {e}")
    finally:
        bridge.openpnp_writer = None
        writer.close()
        await writer.wait_closed()


async def main():
    asyncio.create_task(bridge.connect_moonraker())
    server = await asyncio.start_server(handle_openpnp, "0.0.0.0", OPENPNP_LISTEN_PORT, reuse_address=True)
    print(f"Bridge sẵn sàng tại Port {OPENPNP_LISTEN_PORT} (Strict Klipper OK)...")
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())
