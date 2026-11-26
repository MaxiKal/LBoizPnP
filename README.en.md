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
  <a href="#getting-started">Getting started</a> ·
  <a href="#status">Status</a>
</p>

<a name="hardware"></a>

## What changed from LumenPnP

| Area | LBoizPnP design |
| --- | --- |
| **Frame and legs** | Custom front and rear legs mount to an aluminum extrusion frame. [Browse frame and printable part models](./3D/STLs). |
| **Juki nozzle** | The toolhead uses a Juki nozzle. A vacuum pump and solenoid valve control component pickup and release. |
| **LPC1769 mainboard** | The in-house KiCad board uses an LPC1769 MCU, supports TMC2209 stepper drivers over UART, and provides outputs for the vacuum pump, valve, and camera lighting. [See the mainboard documentation](./PCB/README.md). |

<p align="center">
  <img src="./PCB/images/LPC1769_LBoizPnP_v1.2.png" alt="Top view of the LBoizPnP v1.2 mainboard with the LPC1769 MCU and stepper driver sockets" width="540">
</p>

<a name="architecture"></a>

## Control architecture

Control commands travel from OpenPnP to the mainboard. The top and bottom cameras send images to OpenPnP for component detection and alignment.

```mermaid
flowchart TD
    Camera["Top and bottom cameras"] -.->|"Images"| OpenPnP["OpenPnP"]
    OpenPnP -->|"G-code over TCP"| Bridge["LBoizBridge"]
    Bridge -->|"WebSocket"| Moonraker["Moonraker"]
    Moonraker --> Klipper["Klipper · host"]
    Klipper -->|"Scheduled motion commands"| Mainboard["LPC1769 mainboard · Klipper MCU"]
    Mainboard --> Motors["TMC2209 drivers · motors"]
    Mainboard --> Outputs["Pump · valve · camera lights"]
    Endstops["Endstops"] --> Mainboard

    classDef app fill:#dbeafe,stroke:#2563eb,color:#10254a
    classDef host fill:#f3e8ff,stroke:#9333ea,color:#341556
    classDef board fill:#dcfce7,stroke:#16a34a,color:#0b3b24
    class OpenPnP,Camera app
    class Bridge,Moonraker,Klipper host
    class Mainboard,Motors,Outputs,Endstops board
```

- **Placement:** OpenPnP manages placement jobs and component coordinates. [OpenPnP configurations](./OpenPnP)
- **Communication:** LBoizBridge receives G-code over TCP and sends it to Moonraker over WebSocket. [Bridge setup guide](./Klipper/README.md)
- **Hardware control:** The Klipper host schedules motion. The LPC1769 MCU executes commands on the board and reads the endstop signals. [Mainboard documentation](./PCB/README.md)

Equivalent pick-and-place software needs a compatible interface to send commands to Klipper.

<a name="resources"></a>

## Design and configuration files

| Resource | Contents |
| --- | --- |
| [CAD · STL and 3MF](./3D/STLs) | 3D models of the frame assembly, legs, camera mounts, and other assembly parts. |
| [Electronics · Mainboard and PCB](./PCB/README.md) | Mainboard overview. Dated design packages are in [PCB/Mainboard](./PCB/Mainboard). |
| [Mainboard BOM · 2026-09-20](./PCB/Mainboard/FAB_2026-09-20/BOM) | An example of the parts lists included with a fabrication package. Use the BOM from the same package as your board when ordering parts. |
| [Firmware · LPC1769](./Bootloader_Firmware/README.md) | Flashing instructions for the DFU bootloader, Katapult, and Klipper firmware. |
| [Klipper · Bridge and configuration](./Klipper/README.md) | LBoizBridge installation and setup for `printer.cfg` and `macro.pnp.cfg`. |
| [OpenPnP · Machine configuration](./OpenPnP) | Dated configuration snapshots and [example vision pipelines](./OpenPnP/README.md). |

<a name="getting-started"></a>

## Getting started

1. Start with the [frame CAD and printable part models](./3D/STLs) to identify the legs and mounts.
2. Choose the [mainboard design package](./PCB/Mainboard) that matches your board revision. Check the schematic before connecting power, motors, and endstops.
3. Follow the [LPC1769 flashing guide](./Bootloader_Firmware/README.md), then set up [Klipper and LBoizBridge](./Klipper/README.md) with a configuration that matches your hardware.
4. Open [OpenPnP](./OpenPnP). Check axis directions and endstops before running `Home All`, then calibrate the cameras, nozzle, and pick-and-place locations.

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
