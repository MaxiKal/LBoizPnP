# LBoizPnP Custom Mainboard

<p><a href="./README.md">Tiếng Việt (VN)</a> · <strong>English (EN)</strong></p>

![LBoizPnP LPC1769 mainboard](images/LPC1769_LBoizPnP_v1.2.png)

This directory contains the hardware design files for the LBoizPnP mainboard. The board connects the microcontroller running Klipper to the actuators in the pick-and-place machine.

## PCB connector map

[![LBoizPnP component-side map showing the motor, vacuum, sensor, light, power, and USB connectors](./images/LBoizPnP_PCB_IO.en.png)](./images/LBoizPnP_PCB_IO.en.png)

[Open the editable Draw.io diagram](./LBoizPnP_PCB_IO.drawio). The file contains **Vietnamese** and **English** pages.

Select the image to view it at full size. Connector names and functions were checked against the [repository’s KiCad design archive](./Mainboard/LBoizPnP_ProjectKiCAD.zip). X-STOP is aligned with Y-STOP and Z-STOP in the illustration.

- **UART** uses connector J9. **Select DC** uses jumper J2.
- **TMC2209 sockets** use pin 7 (STEP), pin 8 (DIR), pin 1 (EN), and pin 4 (UART through M3). Pin 10 supplies 3.3 V logic, pin 16 supplies motor VIN, and pins 9 and 15 are GND. Motor outputs on pins 11–14 are **1B, 1A, 2A, 2B** in that order.
- **Motor connector J25** routes to the **C1** driver socket J24, as shown by the connections and board silkscreen. **Y1** uses J23 and driver socket J22.
- **Vacuum outputs J10–J13** are labeled with their LPC1769 control GPIOs. The pumps use `P1.26` and `P2.1`. The valves use `P1.24` and `P2.0`. The connectors supply switched power to the loads, with jumpers J30–J33 selecting the supply. VIN is the fused input rail. Check the schematic for pin order and polarity.

## Hardware features

- **Power supply and protection:** The design includes a 10 A fuse and an SS56 Schottky diode (5 A / 60 V) for reverse-polarity protection. An LMR14030 buck converter supplies the 5 V logic rail from the 24 V power input.
- **Motion control:** The board provides sockets for **TMC2209** drivers. The drivers communicate with the MCU over UART and support microstepping and StealthChop2 for quieter operation.
- **Load switching:** Power MOSFETs and flyback diodes switch the vacuum pump and the Juki nozzle's solenoid valve. The board also controls the vision LEDs.
- **Fabrication:** The layout uses a shared coordinate origin for automated SMT assembly.

## Design and fabrication files

| File | Purpose |
| --- | --- |
| **Schematic** | Trace circuit connections and troubleshoot signals. |
| **BlockDiagram** | Review power rails and connections between board subsystems. |
| **Gerber** | Fabrication archive containing the copper, silkscreen, and solder mask layers. |
| **BOM** | Parts list with manufacturer part numbers and quantities for sourcing or assembly. |
| **AssemblyTop** | Top-side assembly drawing for locating connectors and checking component orientation during hand assembly. |
| **DrillMap** | Hole and via diameters and positions. |
| **3DPCB** | Solid STEP model for enclosure design in CAD software such as SolidWorks or Fusion 360. |
