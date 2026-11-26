# LBoizPnP Custom Mainboard

<p><a href="./README.md">Tiếng Việt (VN)</a> · <strong>English (EN)</strong></p>

![LBoizPnP LPC1769 mainboard](images/LPC1769_LBoizPnP_v1.2.png)

## Overview

The LBoizPnP mainboard was designed in KiCad for the SMT pick-and-place machine. Its **NXP LPC1769** microcontroller runs Klipper and connects to the host through USB Type-B. The board controls six stepper channels, reads endstops and sensors, and switches the vacuum pumps, solenoid valves, fan, and lights.

## Board functions

| Group | Ports and functions |
| --- | --- |
| **Power and Select DC** | **DC IN** accepts 12–24 V DC through a fuse. **Select DC** chooses the 5 V logic supply from USB or the on-board power supply. |
| **Stepper motors** | Six **TMC2209** sockets drive **X, Y0, Y1, Z, A, B**, each with a matching four-pin motor connector. |
| **Endstops** | **X-STOP, Y-STOP, and Z-STOP** report the axis home and travel-limit signals to the LPC1769. |
| **Sensors** | **SENSOR0** and **SENSOR1** accept external sensor signals. |
| **Pumps, valves, and SEL PIN** | Four outputs control two vacuum pumps and two solenoid valves. Each output has a **SEL PIN** jumper to select **5 V or 24 V** for its load. |
| **Fan and lights** | **FAN0** drives the fan. **LED_UP** and **LED_DOWN** control the upper and lower camera lights; **LED_SYS** drives the system light. |
| **USB and firmware flashing** | **USB Type-B** connects to the Klipper host. **UART** is used for bootloader flashing. **BOOT** enters ISP mode and **RESET** restarts the MCU. |

## PCB I/O connector map

[![LBoizPnP component-side map showing motor, vacuum, sensor, light, power, USB, and SEL PIN connectors](./images/LBoizPnP_PCB_IO.en.png)](./images/LBoizPnP_PCB_IO.en.png)

## Design and fabrication files

| File | Purpose |
| --- | --- |
| **Schematic** | Trace circuit connections and troubleshoot signals. |
| **BlockDiagram** | Review power rails and connections between board subsystems. |
| [**I/O map · Draw.io**](./LBoizPnP_PCB_IO.drawio) | Editable version of the PCB I/O connector map. |
| **Gerber** | Fabrication archive containing the copper, silkscreen, and solder mask layers. |
| **BOM** | Parts list with manufacturer part numbers and quantities for sourcing or assembly. |
| **AssemblyTop** | Top-side assembly drawing for locating connectors and checking component orientation during hand assembly. |
| **DrillMap** | Hole and via diameters and positions. |
| **3DPCB** | Solid STEP model for enclosure design in CAD software such as SolidWorks or Fusion 360. |
