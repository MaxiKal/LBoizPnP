<h1 align="center">LBoizPnP</h1>

<p align="center"><a href="./README.md">Tiếng Việt (VN)</a> · <a href="./README.en.md"><strong>English (EN)</strong></a></p>

<p align="center">
  <strong>An SMT pick-and-place machine based on LumenPnP</strong><br>
  LBoizPnP is a modified build of <a href="https://github.com/opulo-inc/lumenpnp">Opulo’s LumenPnP</a>, with a custom frame and leg design, a Juki nozzle, and an in-house LPC1769 mainboard.
  <br>Use <a href="./OpenPnP">OpenPnP</a> or equivalent pick-and-place software that can integrate with Klipper.
</p>

<p align="center">
  <img src="./Images/LBoizPnP.png" alt="3D render of LBoizPnP showing the custom frame legs and the toolhead on the X-axis gantry" width="1000">
</p>

<p align="center">
  <a href="#hardware">Hardware</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="#getting-started">Getting started</a> ·
  <a href="#resources">Design files</a> ·
  <a href="#status">Status</a> ·
  <a href="#contributing">Contributing</a>
</p>

<a name="hardware"></a>

## What changed from LumenPnP

| Area | LBoizPnP design |
| --- | --- |
| **LPC1769 mainboard** | In-house KiCad board with connections for motors, endstops, sensors, pumps, valves, and camera lighting. [Mainboard documentation](./PCB/README.en.md) |
| **Klipper firmware** | Klipper handles motion control and integrates with OpenPnP through LBoizBridge and Moonraker. [Klipper configuration](./Klipper/README.en.md) |
| **Plug-in TMC2209 drivers** | Socketed stepper drivers communicate with the MCU over UART and can be replaced individually. |
| **Compact desktop frame** | The aluminum extrusion frame uses custom front and rear legs and takes up less bench space than LumenPnP. [Frame and printable part models](./3D/STLs) |
| **Belt tensioning** | Redesigned belt tensioners and clamps let you adjust belt tension during assembly and maintenance. [Belt tensioner model](./3D/STLs/BeltTension_x3.stl) |
| **Juki nozzle** | The toolhead uses a Juki nozzle. A vacuum pump and solenoid valve control component pickup and release. |
| **COB LED strip lighting** | COB LED strips provide a continuous band of light in the cameras’ viewing area. |
| **Vacuum pressure sensing** | A pressure sensor checks whether the nozzle reaches the configured vacuum threshold during pickup for more precise pickup confirmation. |

<p align="center">
  <img src="./PCB/images/LPC1769_LBoizPnP_v1.2.png" alt="Top view of the LBoizPnP v1.2 mainboard with the LPC1769 MCU and stepper driver sockets" width="800">
</p>

<a name="architecture"></a>

## Control architecture

![Control diagram. The top and bottom cameras send images to OpenPnP. Commands go from OpenPnP through the Klipper host to the LPC1769 mainboard, which controls the motors, pump, valve, and lights.](./Images/LBoizPnP_Control_Architecture.en.png)

OpenPnP sends G-code over TCP to **LBoizBridge**. The bridge relays it over WebSocket to **Moonraker**, and Klipper handles motion. The mainboard reads the endstop signals.

Equivalent pick-and-place software can be used if it can communicate with Klipper. [Configuration guide](./Klipper/README.en.md)

<a name="getting-started"></a>

## Getting started

### 1. Assemble the frame

1. 3D print the parts from the [STL files](./3D/STLs), or open [`Frame.3mf`](./3D/STLs/Frame.3mf) in your slicer to use the preset print settings. Check the printer and material profiles before printing. **PETG or ABS** is recommended.
2. Assemble the frame and axes, then fit the Juki nozzle, top and bottom cameras, and light mounts. Check frame squareness, belt tension, and unobstructed travel before applying power.

### 2. Connect the mainboard

1. Disconnect power. Use the [connector map and mainboard documentation](./PCB/README.en.md) to check your board revision, TMC2209 orientation, motor connectors, and endstops.
2. Wire the pump, valve, lights, and sensors according to the schematic for your board. Check DC IN polarity, the selected supply for the vacuum loads, and the mainboard-to-host connection before applying power.

### 3. Flash the bootloader and configure firmware

1. Choose **Method 2: Linux only (lpc21isp)** in the [LPC1769 flashing guide](./Bootloader_Firmware/README.en.md). Use the FT232RL adapter and follow the **DFU bootloader → Katapult → Klipper** sequence.
2. Install Klipper and Moonraker using the KIAUH section of the flashing guide, then set up [LBoizBridge](./Klipper/README.en.md). Select a suitable configuration from the [Klipper directory](./Klipper). Check `printer.cfg`, `macro.pnp.cfg`, and every file referenced by `[include …]`. Set `[mcu]` to the **USB or UART** interface used by the firmware.
3. Confirm that Klipper connects to the MCU and that LBoizBridge is running before starting OpenPnP.

### 4. Configure OpenPnP

1. Close OpenPnP and back up your current configuration directory. OpenPnP 2 uses these default paths
   - **Windows** `C:\Users\your_username\.openpnp2\`
   - **Linux** `/home/your_username/.openpnp2`
2. Choose a compatible [OpenPnP snapshot](./OpenPnP). Use `machine.xml`, `vision-settings.xml`, `parts.xml`, and `packages.xml` from the same snapshot. Include `boards.xml` and `panels.xml` if you need the associated board or panel data.
3. Reopen OpenPnP. In the driver's TCP settings, use **local IP `127.0.0.1`** and **port `25001`** when OpenPnP and LBoizBridge run on the same Klipper host. If OpenPnP runs on another computer, use the LAN IP of the machine running LBoizBridge. Select your cameras and refer to the [example vision pipelines](./OpenPnP/README.en.md).

### 5. Calibrate and test

1. Verify each endstop signal and axis direction at low speed before running `Home All`. Test the cameras, lights, pump, and valve individually.
2. Use **Issues & Solutions** to calibrate the cameras, nozzle, and placement coordinates. Dry-run one cycle, then test with a single component. [OpenPnP calibration guide](https://github.com/openpnp/openpnp/wiki/Setup-and-Calibration)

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

<a name="contributing"></a>

## Contributing

You can report issues or suggest improvements to the hardware, firmware, OpenPnP configuration, and documentation. When reporting an issue, include the board revision or configuration you are using and the steps to reproduce it. In a pull request, describe the change and how you tested it.

### Software used

| Software | Role in LBoizPnP |
| --- | --- |
| **KiCad** | Creates the schematic, PCB layout, and fabrication files for the LPC1769 mainboard. [Mainboard documentation](./PCB/README.en.md) |
| **Shapr3D** | Models the frame and mechanical parts in 3D. [CAD and STL files](./3D/STLs) |
| **Bambu Studio** | Arranges parts on build plates and stores print settings. [`Frame.3mf` print project](./3D/STLs/Frame.3mf) |
| **OpenPnP** | Manages placement jobs, camera calibration, and image processing. [Machine configurations and vision pipelines](./OpenPnP/README.en.md) |
| **KIAUH** | Installs Klipper, Moonraker, and Mainsail on the Linux host. [Installation guide](./Bootloader_Firmware/README.en.md) |
| **Klipper** | Controls motion and I/O through the LPC1769 MCU. [Klipper configuration](./Klipper/README.en.md) |
| **Moonraker and LBoizBridge** | Relay G-code from OpenPnP to Klipper over TCP and WebSocket. [LBoizBridge source](./Klipper/lboizbridge.py) |
| **Mainsail** | Provides a web interface for Klipper status and configuration files. [Example configuration](./Klipper/2026-09-18/mainsail.cfg) |
| **Katapult** | Bootloader used to flash Klipper firmware onto the LPC1769. [Flashing guide](./Bootloader_Firmware/README.en.md) |

## Credits

Thanks to Opulo and the LumenPnP community for publishing the design that LBoizPnP builds on. [LumenPnP source repository](https://github.com/opulo-inc/lumenpnp)
