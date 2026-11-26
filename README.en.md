<h1 align="center">LBoizPnP</h1>

<p align="center"><a href="./README.md">Tiếng Việt (VN)</a> · <a href="./README.en.md"><strong>English (EN)</strong></a></p>

<p align="center">
  <strong>An SMT pick-and-place machine based on LumenPnP</strong><br>
  LBoizPnP is a modified build of <a href="https://github.com/opulo-inc/lumenpnp">Opulo’s LumenPnP</a>, with a custom frame and leg design, a Juki nozzle, and an in-house LPC1769 mainboard.
  <br>Use <a href="./OpenPnP">OpenPnP</a> or equivalent pick-and-place software that can integrate with Klipper.
</p>

<p align="center">
  <img src="./Images/LBoizPnP.png" alt="3D render of LBoizPnP showing the custom frame legs and the toolhead on the X-axis gantry" width="860">
</p>

<p align="center">
  <a href="#hardware">Hardware</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="#resources">Design files</a> ·
  <a href="#status">Status</a>
</p>

<a name="hardware"></a>

## What changed from LumenPnP

| Area | LBoizPnP design |
| --- | --- |
| **Frame and legs** | Custom front and rear legs mount to an aluminum extrusion frame. [Browse frame and printable part models](./3D/STLs). |
| **Juki nozzle** | The toolhead uses a Juki nozzle. A vacuum pump and solenoid valve control component pickup and release. |
| **LPC1769 mainboard** | The in-house KiCad board uses an LPC1769 MCU, supports TMC2209 stepper drivers over UART, and provides outputs for the vacuum pump, valve, and camera lighting. [See the mainboard documentation](./PCB/README.en.md). |

<p align="center">
  <img src="./PCB/images/LPC1769_LBoizPnP_v1.2.png" alt="Top view of the LBoizPnP v1.2 mainboard with the LPC1769 MCU and stepper driver sockets" width="540">
</p>

<a name="architecture"></a>

## Control architecture

> **Placement commands**
>
> **OpenPnP** → **LBoizBridge** → **Moonraker / Klipper** → **LPC1769 mainboard**

| Signal | Role |
| --- | --- |
| 📷 **Images** | The top and bottom cameras send images to OpenPnP to locate and align components. |
| ⚙️ **Machine control** | The mainboard receives commands from Klipper to control the motors, pump, valve, and camera lights. Endstops send signals back to the mainboard. |

OpenPnP sends G-code to LBoizBridge over TCP. The bridge relays commands to Moonraker over WebSocket for Klipper to process. Equivalent pick-and-place software can be used if it can communicate with Klipper. [Configuration guide](./Klipper/README.en.md)

<a name="resources"></a>

## Design and configuration files

| Resource | Contents |
| --- | --- |
| [CAD · STL and 3MF](./3D/STLs) | 3D models of the frame assembly, legs, camera mounts, and other assembly parts. |
| [Mainboard](./PCB/README.en.md) | Mainboard overview. Dated design packages are in [PCB/Mainboard](./PCB/Mainboard). |
| [Mainboard BOM · 2026-09-20](./PCB/Mainboard/FAB_2026-09-20/BOM) | An example of the parts lists included with a fabrication package. Use the BOM from the same package as your board when ordering parts. |
| [Firmware · LPC1769](./Bootloader_Firmware/README.en.md) | Flashing instructions for the DFU bootloader, Katapult, and Klipper firmware. |
| [Klipper · Bridge and configuration](./Klipper/README.en.md) | LBoizBridge installation and setup for `printer.cfg` and `macro.pnp.cfg`. |
| [OpenPnP · Machine configuration](./OpenPnP) | Dated configuration snapshots and [example vision pipelines](./OpenPnP/README.en.md). |

<a name="status"></a>

## Documented project status

This table summarizes the status recorded in the original project documentation. See the dated snapshots above for the corresponding design and configuration files.

| Subsystem | Recorded status |
| --- | --- |
| Mechanical | Frame and axis assemblies installed. |
| Software integration | Communication between OpenPnP and Klipper set up. |
| LPC1769 mainboard | Design files and dated fabrication packages available. |
| Motion | Axis tuning and repeatability checks in progress. |
| Machine vision | Example bottom-camera and fiducial pipelines available. Camera integration is in progress. |
| Automatic feeders | The original project documentation records this work as pending. |

## Credits

Thanks to Opulo and the LumenPnP community for publishing the design that LBoizPnP builds on. [LumenPnP source repository](https://github.com/opulo-inc/lumenpnp)
