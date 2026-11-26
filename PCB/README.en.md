# LBoizPnP Custom Mainboard

<p><a href="./README.md">Tiếng Việt (VN)</a> · <strong>English (EN)</strong></p>

![LBoizPnP LPC1769 mainboard](images/LPC1769_LBoizPnP_v1.2.png)

This directory contains the hardware design files for the LBoizPnP mainboard. The board connects the microcontroller running Klipper to the actuators in the pick-and-place machine.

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
