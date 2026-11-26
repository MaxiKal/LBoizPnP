// Render the binary STL parts into small, dependency-free PNG previews.
// Run from this folder: node tools/render-stl-thumbnails.mjs
import fs from "node:fs";
import path from "node:path";
import zlib from "node:zlib";
import { fileURLToPath } from "node:url";

const cadDir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const stlDir = path.join(cadDir, "STLs");
const outputDir = path.join(cadDir, "previews");
const width = 320;
const height = 220;
const pixels = Buffer.alloc(width * height * 4);
const depth = new Float32Array(width * height);
const background = [247, 250, 253];

const crcTable = Array.from({ length: 256 }, (_, i) => {
  let c = i;
  for (let j = 0; j < 8; j++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  return c >>> 0;
});

function chunk(type, data) {
  const typeBytes = Buffer.from(type);
  const length = Buffer.alloc(4);
  length.writeUInt32BE(data.length);
  const crcInput = Buffer.concat([typeBytes, data]);
  let crc = 0xffffffff;
  for (const b of crcInput) crc = crcTable[(crc ^ b) & 255] ^ (crc >>> 8);
  const checksum = Buffer.alloc(4);
  checksum.writeUInt32BE((crc ^ 0xffffffff) >>> 0);
  return Buffer.concat([length, crcInput, checksum]);
}

function savePng(filename) {
  const scanlines = Buffer.alloc((width * 4 + 1) * height);
  for (let y = 0; y < height; y++) {
    const out = y * (width * 4 + 1);
    scanlines[out] = 0;
    pixels.copy(scanlines, out + 1, y * width * 4, (y + 1) * width * 4);
  }
  const header = Buffer.alloc(13);
  header.writeUInt32BE(width, 0);
  header.writeUInt32BE(height, 4);
  header[8] = 8;
  header[9] = 6;
  const png = Buffer.concat([
    Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]),
    chunk("IHDR", header),
    chunk("IDAT", zlib.deflateSync(scanlines, { level: 9 })),
    chunk("IEND", Buffer.alloc(0)),
  ]);
  fs.writeFileSync(filename, png);
}

function project(x, y, z) {
  return [(x - y) * 0.70710678, (x + y) * 0.40824829 - z * 0.81649658,
    (x + y + z) * 0.57735027];
}

function render(stlPath, pngPath) {
  const data = fs.readFileSync(stlPath);
  const triangleCount = data.readUInt32LE(80);
  if (data.length !== 84 + triangleCount * 50) {
    throw new Error(`Unsupported STL encoding: ${path.basename(stlPath)}`);
  }
  const triangles = new Array(triangleCount);
  let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
  for (let i = 0; i < triangleCount; i++) {
    const offset = 84 + i * 50;
    const points = [];
    for (let v = 0; v < 3; v++) {
      const base = offset + 12 + v * 12;
      const p = project(data.readFloatLE(base), data.readFloatLE(base + 4),
        data.readFloatLE(base + 8));
      points.push(p);
      minX = Math.min(minX, p[0]); maxX = Math.max(maxX, p[0]);
      minY = Math.min(minY, p[1]); maxY = Math.max(maxY, p[1]);
    }
    const nx = data.readFloatLE(offset);
    const ny = data.readFloatLE(offset + 4);
    const nz = data.readFloatLE(offset + 8);
    const normalSize = Math.hypot(nx, ny, nz) || 1;
    const light = Math.max(0, (nx * 0.35 - ny * 0.45 + nz * 0.82) / normalSize);
    triangles[i] = { points, shade: 0.56 + light * 0.44 };
  }
  const scale = Math.min((width - 40) / Math.max(maxX - minX, 0.001),
    (height - 30) / Math.max(maxY - minY, 0.001));
  const centerX = (minX + maxX) / 2;
  const centerY = (minY + maxY) / 2;
  for (let i = 0; i < pixels.length; i += 4) {
    pixels[i] = background[0]; pixels[i + 1] = background[1];
    pixels[i + 2] = background[2]; pixels[i + 3] = 255;
  }
  depth.fill(-Infinity);
  for (const { points, shade } of triangles) {
    const p = points.map(([x, y, d]) =>
      [(x - centerX) * scale + width / 2, (y - centerY) * scale + height / 2, d]);
    const [a, b, c] = p;
    const denominator = (b[1] - c[1]) * (a[0] - c[0])
      + (c[0] - b[0]) * (a[1] - c[1]);
    if (Math.abs(denominator) < 0.001) continue;
    const x0 = Math.max(0, Math.floor(Math.min(a[0], b[0], c[0])));
    const x1 = Math.min(width - 1, Math.ceil(Math.max(a[0], b[0], c[0])));
    const y0 = Math.max(0, Math.floor(Math.min(a[1], b[1], c[1])));
    const y1 = Math.min(height - 1, Math.ceil(Math.max(a[1], b[1], c[1])));
    const color = [Math.round(67 * shade), Math.round(139 * shade),
      Math.round(187 * shade)];
    for (let y = y0; y <= y1; y++) {
      for (let x = x0; x <= x1; x++) {
        const px = x + 0.5, py = y + 0.5;
        const u = ((b[1] - c[1]) * (px - c[0])
          + (c[0] - b[0]) * (py - c[1])) / denominator;
        const v = ((c[1] - a[1]) * (px - c[0])
          + (a[0] - c[0]) * (py - c[1])) / denominator;
        const w = 1 - u - v;
        if (u < -0.0001 || v < -0.0001 || w < -0.0001) continue;
        const index = y * width + x;
        const distance = u * a[2] + v * b[2] + w * c[2];
        if (distance <= depth[index]) continue;
        depth[index] = distance;
        const byte = index * 4;
        pixels[byte] = color[0]; pixels[byte + 1] = color[1];
        pixels[byte + 2] = color[2];
      }
    }
  }
  savePng(pngPath);
}

fs.mkdirSync(outputDir, { recursive: true });
for (const name of fs.readdirSync(stlDir).filter(name => name.toLowerCase().endsWith(".stl"))) {
  render(path.join(stlDir, name), path.join(outputDir, name.replace(/\.stl$/i, ".png")));
  process.stdout.write(`Rendered ${name}\n`);
}
