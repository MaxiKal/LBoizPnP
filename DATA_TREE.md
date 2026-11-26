# Cây dữ liệu GitHub – LBoizPnP

> Tạo tự động từ `D:\Workspace\PnP\LittleBoizPnP\github\LBoizPnP` vào 2026-11-14 22:15:55.
>
> Phạm vi: 58 thư mục và 410 tệp; loại trừ thư mục `.git`.

## Cấu trúc thư mục

```text
LBoizPnP/
├── 3D/
│   ├── CAD/
│   └── STLs/
│       ├── BackLeg_Left_x1.stl
│       ├── BackLeg_Right_x1.stl
│       ├── BeltClamp_6x.stl
│       ├── BeltTension_x3.stl
│       ├── CamBot_Led_x1.stl
│       ├── CamBot_Mount_x1.stl
│       ├── CamBot_Plate_x1.stl
│       ├── CamTop_Led_x1.stl
│       ├── Frame.3mf
│       ├── FrontLeg_Left_x1.stl
│       ├── FrontLeg_Right_x1.stl
│       ├── R-Mount_x1.stl
│       ├── X-Gantry_Back_x1.stl
│       ├── X-Gantry_Front_x1.stl
│       ├── X-Mount_Left_x1.stl
│       ├── X-Mount_Right_x1.stl
│       ├── Y-Mount_Left_x1.stl
│       ├── Y-Mount_Right_x1.stl
│       ├── Z-Mount_Left_x1.stl
│       └── Z-Mount_Right_x1.stl
├── BOM/
├── Bootloader_Firmware/
│   ├── images/
│   │   ├── image0.png
│   │   ├── image1.png
│   │   ├── image2.png
│   │   ├── image3.png
│   │   ├── image4.png
│   │   ├── image5.png
│   │   └── image6.png
│   ├── DFU-Bootloader.bin
│   ├── DFU-Bootloader.hex
│   ├── katapult.bin
│   └── README.md
├── Images/
│   └── LBoizPnP.png
├── Klipper/
│   ├── .theme/
│   │   ├── main-background.png
│   │   ├── sidebar-background.png
│   │   └── sidebar-logo.gif
│   ├── 2026-06-11/
│   │   ├── macro.pnp.cfg
│   │   ├── mainsail.cfg
│   │   ├── moonraker.conf
│   │   ├── PnP_Demo.cfg
│   │   ├── printer.cfg
│   │   └── test_stepper.cfg
│   ├── 2026-08-03/
│   │   ├── macro.cfg
│   │   ├── pnp_klipper_bridge.py
│   │   ├── printer.cfg
│   │   └── README.md
│   ├── 2026-08-05/
│   │   ├── macro.cfg
│   │   ├── macro.pnp.cfg
│   │   ├── PnP_Demo.cfg
│   │   ├── pnp_klipper_bridge.py
│   │   ├── printer.cfg
│   │   ├── README.md
│   │   └── test_stepper.cfg
│   ├── 2026-09-18/
│   │   ├── macro.pnp.cfg
│   │   ├── mainsail.cfg
│   │   ├── moonraker.conf
│   │   ├── PnP_Demo.cfg
│   │   ├── printer.cfg
│   │   ├── printer_090926.cfg
│   │   └── test_stepper.cfg
│   ├── 2026-09-22/
│   │   ├── macro.pnp.cfg
│   │   └── printer.cfg
│   ├── lboizbridge.py
│   └── README.md
├── OpenPnP/
│   ├── 2026-08-03/
│   │   ├── boards.xml
│   │   ├── machine.xml
│   │   ├── packages.xml
│   │   ├── panels.xml
│   │   ├── parts.xml
│   │   ├── script-state.xml
│   │   └── vision-settings.xml
│   ├── 2026-08-05/
│   │   ├── boards.xml
│   │   ├── machine.xml
│   │   ├── packages.xml
│   │   ├── panels.xml
│   │   ├── parts.xml
│   │   ├── script-state.xml
│   │   └── vision-settings.xml
│   ├── 2026-08-26/
│   │   ├── boards.xml
│   │   ├── machine.xml
│   │   ├── packages.xml
│   │   ├── panels.xml
│   │   ├── parts.xml
│   │   ├── script-state.xml
│   │   └── vision-settings.xml
│   ├── 2026-09-17/
│   │   ├── boards.xml
│   │   ├── machine.xml
│   │   ├── packages.xml
│   │   ├── panels.xml
│   │   ├── parts.xml
│   │   ├── script-state.xml
│   │   └── vision-settings.xml
│   ├── 2026-09-18/
│   │   ├── boards.xml
│   │   ├── machine.xml
│   │   ├── packages.xml
│   │   ├── panels.xml
│   │   ├── parts.xml
│   │   ├── script-state.xml
│   │   └── vision-settings.xml
│   ├── 2026-09-19/
│   │   ├── boards.xml
│   │   ├── machine.xml
│   │   ├── packages.xml
│   │   ├── panels.xml
│   │   ├── parts.xml
│   │   ├── script-state.xml
│   │   └── vision-settings.xml
│   ├── 2026-10-2-linuxtest/
│   │   ├── boards.xml
│   │   ├── machine.xml
│   │   ├── packages.xml
│   │   ├── panels.xml
│   │   ├── parts.xml
│   │   ├── script-state.xml
│   │   └── vision-settings.xml
│   ├── 2026-14-10-linux-fi1/
│   │   ├── boards.xml
│   │   ├── machine.xml
│   │   ├── packages.xml
│   │   ├── panels.xml
│   │   ├── parts.xml
│   │   ├── script-state.xml
│   │   └── vision-settings.xml
│   ├── 2026-9-25-linuxtest/
│   │   ├── boards.xml
│   │   ├── machine.xml
│   │   ├── packages.xml
│   │   ├── panels.xml
│   │   ├── parts.xml
│   │   ├── script-state.xml
│   │   └── vision-settings.xml
│   ├── 2026-9-28-linuxtest/
│   │   ├── boards.xml
│   │   ├── machine.xml
│   │   ├── packages.xml
│   │   ├── panels.xml
│   │   ├── parts.xml
│   │   ├── script-state.xml
│   │   └── vision-settings.xml
│   ├── 2026-9-30-linuxtest/
│   │   ├── boards.xml
│   │   ├── machine.xml
│   │   ├── packages.xml
│   │   ├── panels.xml
│   │   ├── parts.xml
│   │   ├── script-state.xml
│   │   └── vision-settings.xml
│   ├── 6-11-2026-openpnp/
│   │   ├── boards.xml
│   │   ├── machine.xml
│   │   ├── packages.xml
│   │   ├── panels.xml
│   │   ├── parts.xml
│   │   ├── script-state.xml
│   │   └── vision-settings.xml
│   ├── LBoiz_Scripts/
│   │   ├── README.md
│   │   ├── reset_camera_bottom.py
│   │   └── reset_camera_top.py
│   └── README.md
├── PCB/
│   ├── Fiducial/
│   │   ├── out/
│   │   │   ├── datum-B_Cu.gbr
│   │   │   ├── datum-B_Mask.gbr
│   │   │   ├── datum-B_Paste.gbr
│   │   │   ├── datum-B_Silkscreen.gbr
│   │   │   ├── datum-drl_map.gbr
│   │   │   ├── datum-Edge_Cuts.gbr
│   │   │   ├── datum-F_Cu.gbr
│   │   │   ├── datum-F_Mask.gbr
│   │   │   ├── datum-F_Paste.gbr
│   │   │   ├── datum-F_Silkscreen.gbr
│   │   │   ├── datum-job.gbrjob
│   │   │   └── datum.drl
│   │   ├── .gitignore
│   │   ├── datum.kicad_pcb
│   │   ├── datum.kicad_prl
│   │   ├── datum.kicad_pro
│   │   ├── datum.kicad_sch
│   │   ├── datum.lbrn2
│   │   ├── fp-lib-table
│   │   ├── Gerber_Fiducial.zip
│   │   ├── ~datum.kicad_pcb.lck
│   │   └── ~datum.kicad_pro.lck
│   ├── images/
│   │   ├── LPC1769_LBoizPnP_v1.1.png
│   │   ├── LPC1769_LBoizPnP_v1.2.png
│   │   └── LPC1769_LBoizPnP_v1.png
│   ├── Mainboard/
│   │   ├── FAB_2026-06-29/
│   │   │   ├── LBoizPnP_3DPCB_2026-06-29.step
│   │   │   ├── LBoizPnP_AssemblyTop_2026-06-29.pdf
│   │   │   ├── LBoizPnP_BlockDiagram_2026-06-29.pdf
│   │   │   ├── LBoizPnP_BOM_2026-06-29.xlsx
│   │   │   ├── LBoizPnP_DrillMap_2026-06-29.pdf
│   │   │   ├── LBoizPnP_Gerber_2026-06-29.zip
│   │   │   └── LBoizPnP_Schematic_2026-06-29.pdf
│   │   ├── FAB_2026-07-02/
│   │   │   ├── Layout/
│   │   │   │   ├── LPC1769_PNP-B_Cu.pdf
│   │   │   │   ├── LPC1769_PNP-B_Mask.pdf
│   │   │   │   ├── LPC1769_PNP-B_Paste.pdf
│   │   │   │   ├── LPC1769_PNP-B_Silkscreen.pdf
│   │   │   │   ├── LPC1769_PNP-drl_map.pdf
│   │   │   │   ├── LPC1769_PNP-Edge_Cuts.pdf
│   │   │   │   ├── LPC1769_PNP-F_Cu.pdf
│   │   │   │   ├── LPC1769_PNP-F_Mask.pdf
│   │   │   │   ├── LPC1769_PNP-F_Paste.pdf
│   │   │   │   └── LPC1769_PNP-F_Silkscreen.pdf
│   │   │   ├── LBoizPnP_AssemblyTop_2026-07-02.pdf
│   │   │   ├── LBoizPnP_BlockDiagram_2026-06-29.pdf
│   │   │   ├── LBoizPnP_BOM_2026-07-02.xlsx
│   │   │   ├── LBoizPnP_DrillMap_2026-07-02.pdf
│   │   │   ├── LBoizPnP_Gerber_2026-07-02.zip
│   │   │   ├── LBoizPnP_KiCAD_2026-07-02.zip
│   │   │   ├── LBoizPnP_Schematic_2026-07-02.pdf
│   │   │   ├── LittalBoizPnP_3DPCB_2026-07-02.step
│   │   │   └── ~$LBoizPnP_BOM_2026-07-02.xlsx
│   │   ├── FAB_2026-08-03/
│   │   │   ├── 3D_Model/
│   │   │   │   ├── LittalBoizPnP_3DPCB_2026-08-02.step
│   │   │   │   └── LittalBoizPnP_3DPCB_2026-08-02.stl
│   │   │   ├── BOM/
│   │   │   │   ├── LBoiz_PnP_BOM_2026-08-02.csv
│   │   │   │   ├── LBoiz_PnP_BOM_2026-08-02.html
│   │   │   │   └── LBoizPnP_BOM_2026-08-02.xlsx
│   │   │   ├── Gerber/
│   │   │   │   ├── LPC1769_PNP-B_Cu.gbr
│   │   │   │   ├── LPC1769_PNP-B_Mask.gbr
│   │   │   │   ├── LPC1769_PNP-B_Paste.gbr
│   │   │   │   ├── LPC1769_PNP-B_Silkscreen.gbr
│   │   │   │   ├── LPC1769_PNP-drl_map.gbr
│   │   │   │   ├── LPC1769_PNP-Edge_Cuts.gbr
│   │   │   │   ├── LPC1769_PNP-F_Cu.gbr
│   │   │   │   ├── LPC1769_PNP-F_Mask.gbr
│   │   │   │   ├── LPC1769_PNP-F_Paste.gbr
│   │   │   │   ├── LPC1769_PNP-F_Silkscreen.gbr
│   │   │   │   ├── LPC1769_PNP-job.gbrjob
│   │   │   │   └── LPC1769_PNP.drl
│   │   │   ├── LBoizPnP_AssemblyTop_2026-08-02.pdf
│   │   │   ├── LBoizPnP_BlockDiagram_2026-06-29.pdf
│   │   │   ├── LBoizPnP_DrillMap_2026-08-02.pdf
│   │   │   ├── LBoizPnP_Gerber_2026-08-02.zip
│   │   │   ├── LBoizPnP_Layout_2026-08-02.pdf
│   │   │   ├── LBoizPnP_Schematic_2026-08-02.pdf
│   │   │   ├── ~$LBoiz_PnP_BOM_2026-07-26.xlsx
│   │   │   └── ~$LBoizPnP_BOM_2026-07-11.xlsx
│   │   ├── FAB_2026-08-10/
│   │   │   ├── 3D_Model/
│   │   │   │   ├── LittalBoizPnP_3DPCB_2026-08-07.step
│   │   │   │   └── LittalBoizPnP_3DPCB_2026-08-07.stl
│   │   │   ├── BOM/
│   │   │   │   ├── LBoiz_PnP_BOM_2026-08-02.csv
│   │   │   │   ├── LBoiz_PnP_BOM_2026-08-10.html
│   │   │   │   └── LBoizPnP_BOM_2026-08-02.xlsx
│   │   │   ├── Gerber/
│   │   │   │   ├── LPC1769_PNP-B_Cu.gbr
│   │   │   │   ├── LPC1769_PNP-B_Mask.gbr
│   │   │   │   ├── LPC1769_PNP-B_Paste.gbr
│   │   │   │   ├── LPC1769_PNP-B_Silkscreen.gbr
│   │   │   │   ├── LPC1769_PNP-drl_map.gbr
│   │   │   │   ├── LPC1769_PNP-Edge_Cuts.gbr
│   │   │   │   ├── LPC1769_PNP-F_Cu.gbr
│   │   │   │   ├── LPC1769_PNP-F_Mask.gbr
│   │   │   │   ├── LPC1769_PNP-F_Paste.gbr
│   │   │   │   ├── LPC1769_PNP-F_Silkscreen.gbr
│   │   │   │   ├── LPC1769_PNP-job.gbrjob
│   │   │   │   └── LPC1769_PNP.drl
│   │   │   ├── LBoizPnP_AssemblyTop_2026-08-10.pdf
│   │   │   ├── LBoizPnP_BlockDiagram_2026-06-29.pdf
│   │   │   ├── LBoizPnP_DrillMap_2026-08-10.pdf
│   │   │   ├── LBoizPnP_Gerber_2026-08-10.zip
│   │   │   ├── LBoizPnP_Layout_2026-08-10.pdf
│   │   │   ├── LBoizPnP_Schematic_2026-08-07.pdf
│   │   │   ├── ~$LBoiz_PnP_BOM_2026-07-26.xlsx
│   │   │   └── ~$LBoizPnP_BOM_2026-07-11.xlsx
│   │   ├── FAB_2026-08-28/
│   │   │   ├── 3D_Model/
│   │   │   │   ├── LittalBoizPnP_3DPCB_2026-08-28.step
│   │   │   │   └── LittalBoizPnP_3DPCB_2026-08-28.stl
│   │   │   ├── BOM/
│   │   │   │   ├── LBoiz_PnP_BOM_2026-08-028.csv
│   │   │   │   └── LBoiz_PnP_BOM_2026-08-028.html
│   │   │   ├── Gerber/
│   │   │   │   ├── LBoizPnP-B_Cu.gbr
│   │   │   │   ├── LBoizPnP-B_Mask.gbr
│   │   │   │   ├── LBoizPnP-B_Paste.gbr
│   │   │   │   ├── LBoizPnP-B_Silkscreen.gbr
│   │   │   │   ├── LBoizPnP-drl_map.gbr
│   │   │   │   ├── LBoizPnP-Edge_Cuts.gbr
│   │   │   │   ├── LBoizPnP-F_Cu.gbr
│   │   │   │   ├── LBoizPnP-F_Mask.gbr
│   │   │   │   ├── LBoizPnP-F_Paste.gbr
│   │   │   │   ├── LBoizPnP-F_Silkscreen.gbr
│   │   │   │   ├── LBoizPnP-job.gbrjob
│   │   │   │   └── LBoizPnP.drl
│   │   │   ├── LBoizPnP.drl
│   │   │   ├── LBoizPnP_Assembly_2026-08-28.html
│   │   │   ├── LBoizPnP_AssemblyTop_2026-08-28.pdf
│   │   │   ├── LBoizPnP_BlockDiagram_2026-06-29.pdf
│   │   │   ├── LBoizPnP_DrillMap_2026-08-28.pdf
│   │   │   ├── LBoizPnP_Gerber_2026-08-28.zip
│   │   │   ├── LBoizPnP_Layout_2026-08-28.pdf
│   │   │   ├── LBoizPnP_Schematic_2026-08-28.pdf
│   │   │   ├── README_NOTE.txt
│   │   │   ├── ~$LBoiz_PnP_BOM_2026-07-26.xlsx
│   │   │   └── ~$LBoizPnP_BOM_2026-07-11.xlsx
│   │   ├── FAB_2026-09-16/
│   │   │   ├── 3D_Model/
│   │   │   │   ├── LittalBoizPnP_3DPCB_2026-09-16.step
│   │   │   │   └── LittalBoizPnP_3DPCB_2026-09-16.stl
│   │   │   ├── BOM/
│   │   │   │   ├── LBoiz_PnP_AssemblyBOM_2026-09-16.html
│   │   │   │   └── LBoiz_PnP_BOM_2026-09-16.csv
│   │   │   ├── Gerber/
│   │   │   │   ├── LBoizPnP-B_Cu.gbr
│   │   │   │   ├── LBoizPnP-B_Mask.gbr
│   │   │   │   ├── LBoizPnP-B_Paste.gbr
│   │   │   │   ├── LBoizPnP-B_Silkscreen.gbr
│   │   │   │   ├── LBoizPnP-drl_map.gbr
│   │   │   │   ├── LBoizPnP-Edge_Cuts.gbr
│   │   │   │   ├── LBoizPnP-F_Cu.gbr
│   │   │   │   ├── LBoizPnP-F_Mask.gbr
│   │   │   │   ├── LBoizPnP-F_Paste.gbr
│   │   │   │   ├── LBoizPnP-F_Silkscreen.gbr
│   │   │   │   ├── LBoizPnP-job.gbrjob
│   │   │   │   └── LBoizPnP.drl
│   │   │   ├── LBoiz_PnP_AssemblyBOM_2026-09-16.html
│   │   │   ├── LBoizPnP_AssemblyTop_2026-09-16.pdf
│   │   │   ├── LBoizPnP_BlockDiagram_2026-06-29.pdf
│   │   │   ├── LBoizPnP_DrillMap_2026-09-16.pdf
│   │   │   ├── LBoizPnP_Gerber_2026-09-16.zip
│   │   │   ├── LBoizPnP_Layout_2026-09-16.pdf
│   │   │   ├── LBoizPnP_Schematic_2026-09-16.pdf
│   │   │   ├── README_NOTE.txt
│   │   │   ├── ~$LBoiz_PnP_BOM_2026-07-26.xlsx
│   │   │   └── ~$LBoizPnP_BOM_2026-07-11.xlsx
│   │   ├── FAB_2026-09-20/
│   │   │   ├── 3D_Model/
│   │   │   │   ├── LittalBoizPnP_3DPCB_2026-09-16.step
│   │   │   │   └── LittalBoizPnP_3DPCB_2026-09-16.stl
│   │   │   ├── BOM/
│   │   │   │   ├── LBoiz_PnP_AssemblyBOM_2026-09-16.html
│   │   │   │   └── LBoiz_PnP_BOM_2026-09-16.csv
│   │   │   ├── Gerber/
│   │   │   │   ├── LBoizPnP-B_Cu.gbr
│   │   │   │   ├── LBoizPnP-B_Mask.gbr
│   │   │   │   ├── LBoizPnP-B_Paste.gbr
│   │   │   │   ├── LBoizPnP-B_Silkscreen.gbr
│   │   │   │   ├── LBoizPnP-drl_map.gbr
│   │   │   │   ├── LBoizPnP-Edge_Cuts.gbr
│   │   │   │   ├── LBoizPnP-F_Cu.gbr
│   │   │   │   ├── LBoizPnP-F_Mask.gbr
│   │   │   │   ├── LBoizPnP-F_Paste.gbr
│   │   │   │   ├── LBoizPnP-F_Silkscreen.gbr
│   │   │   │   ├── LBoizPnP-job.gbrjob
│   │   │   │   └── LBoizPnP.drl
│   │   │   ├── LBoiz_PnP_AssemblyBOM_2026-09-19.html
│   │   │   ├── LBoizPnP_AssemblyTop_2026-09-19.pdf
│   │   │   ├── LBoizPnP_BlockDiagram_2026-06-29.pdf
│   │   │   ├── LBoizPnP_DrillMap_2026-09-19.pdf
│   │   │   ├── LBoizPnP_Gerber_2026-09-20.zip
│   │   │   ├── LBoizPnP_Layout_2026-09-19.pdf
│   │   │   ├── LBoizPnP_Schematic_2026-09-16.pdf
│   │   │   ├── README_NOTE.txt
│   │   │   ├── ~$LBoiz_PnP_BOM_2026-07-26.xlsx
│   │   │   └── ~$LBoizPnP_BOM_2026-07-11.xlsx
│   │   ├── KiCad_Library/
│   │   │   ├── MaxiK.pretty/
│   │   │   │   ├── 1N4148WS.kicad_mod
│   │   │   │   ├── 1N4148WS.STEP
│   │   │   │   ├── 3P_Female.kicad_mod
│   │   │   │   ├── 3P_Male.kicad_mod
│   │   │   │   ├── AO3401A_AO3400A.kicad_mod
│   │   │   │   ├── AOD4184A.kicad_mod
│   │   │   │   ├── AOD4184A.STEP
│   │   │   │   ├── AP64500.kicad_mod
│   │   │   │   ├── AP64500.STEP
│   │   │   │   ├── ATO_Blade_Fuse_Holder_10A.kicad_mod
│   │   │   │   ├── ATO_Blade_Fuse_Holder_20A.kicad_mod
│   │   │   │   ├── Cap_6.3x7.7mm.kicad_mod
│   │   │   │   ├── Cap_6.3x7.7mm.STEP
│   │   │   │   ├── Capacitor_12.5x13.5.kicad_mod
│   │   │   │   ├── Capacitor_12.5x13.5.STEP
│   │   │   │   ├── Fuse - mini 10A.step
│   │   │   │   ├── Fuse - mini 20A.step
│   │   │   │   ├── Fuse holder BX503-35.step
│   │   │   │   ├── Fuse-mini10A.step
│   │   │   │   ├── FUSE_32V_10A.step
│   │   │   │   ├── FUSE_32V_20A.step
│   │   │   │   ├── HightPowerLED.step
│   │   │   │   ├── Inductor_0605.kicad_mod
│   │   │   │   ├── Inductor_0605.STEP
│   │   │   │   ├── Inductor_7x6.6.kicad_mod
│   │   │   │   ├── Inductor_7x6.6.STEP
│   │   │   │   ├── Inductors_ZD1040.kicad_mod
│   │   │   │   ├── Inductors_ZD1040.STEP
│   │   │   │   ├── KF128-2.54-2P.STEP
│   │   │   │   ├── LED_High_Power.kicad_mod
│   │   │   │   ├── LMR14030.bak
│   │   │   │   ├── LMR14030.kicad_mod
│   │   │   │   ├── LMR14030.kicad_sym
│   │   │   │   ├── LMR14030.STEP
│   │   │   │   ├── LPC1769FBD100.kicad_mod
│   │   │   │   ├── MaxiK_Library.bak
│   │   │   │   ├── MaxiK_Library.kicad_sym
│   │   │   │   ├── Mini Blade Fuse Holder.step
│   │   │   │   ├── Mini_Blade_Fuse_Holder_10A.kicad_mod
│   │   │   │   ├── MiniBladeFuse Holder.step
│   │   │   │   ├── NCE40H12K.kicad_mod
│   │   │   │   ├── NE555DR.kicad_mod
│   │   │   │   ├── NE555DR.STEP
│   │   │   │   ├── P1x02_XH2.54.kicad_mod
│   │   │   │   ├── P1x02_XH2.54.stp
│   │   │   │   ├── P1x03_XH2.54.kicad_mod
│   │   │   │   ├── P1x04_XH2.54.kicad_mod
│   │   │   │   ├── PESD3V3L1BA_PESD5V0S1BA.kicad_mod
│   │   │   │   ├── PinSocket_1x08_P2.54mm_Vertical_Black.step
│   │   │   │   ├── PinSocket_1x08_P2.54mm_Vertical_Red.step
│   │   │   │   ├── RK0971111.kicad_mod
│   │   │   │   ├── RK0971111.stp
│   │   │   │   ├── SD_Card_MSD-4-A.kicad_mod
│   │   │   │   ├── SMA_DO-214AC.kicad_mod
│   │   │   │   ├── SMB_DO-214AA.kicad_mod
│   │   │   │   ├── SMB_DO-214AA.STEP
│   │   │   │   ├── SOT-89-5.iges
│   │   │   │   ├── SOT-89-5.kicad_mod
│   │   │   │   ├── SPDT slide switch SS12D00.step
│   │   │   │   ├── SS14.kicad_mod
│   │   │   │   ├── SS14.STEP
│   │   │   │   ├── SS56-SMA_DO-214AC.STEP
│   │   │   │   ├── Switch_SS12D01.kicad_mod
│   │   │   │   ├── TerminalBlock_KF128_1x02_P5.08.kicad_mod
│   │   │   │   ├── TerminalBlock_Right-Angle_3P_Female.step
│   │   │   │   ├── TerminalBlock_Right-Angle_3P_Male.step
│   │   │   │   ├── TMC2209_CONN.kicad_mod
│   │   │   │   ├── UCC27524ADR.kicad_mod
│   │   │   │   ├── USB-B1HSB6.kicad_mod
│   │   │   │   ├── USB-B1HSB6.step
│   │   │   │   ├── USBLC6-2SC6.kicad_mod
│   │   │   │   ├── XH2.54_3p.stp
│   │   │   │   ├── XH2.54_4p.stp
│   │   │   │   ├── XL1509-12.STEP
│   │   │   │   └── XL1509-12_XL1509-12.kicad_mod
│   │   │   └── MaxiK.pretty.zip
│   │   └── LBoizPnP_ProjectKiCAD.zip
│   └── README.md
└── README.md
```

## Tóm tắt theo thư mục cấp một

| Thư mục | Số thư mục con | Số tệp |
|---|---:|---:|
| `3D/` | 2 | 20 |
| `BOM/` | 0 | 0 |
| `Bootloader_Firmware/` | 1 | 11 |
| `Images/` | 0 | 1 |
| `Klipper/` | 6 | 31 |
| `OpenPnP/` | 13 | 88 |
| `PCB/` | 29 | 258 |
| `README.md` | – | 1 |

## Ghi chú

- `3D/`: mô hình 3D và dữ liệu cơ khí.
- `PCB/`: thiết kế PCB, thư viện KiCad, Gerber, BOM, schematic và mô hình 3D.
- `Klipper/`: firmware và cấu hình điều khiển máy.
- `OpenPnP/`: cấu hình/vận hành OpenPnP.
- `Bootloader_Firmware/`: mã và tệp firmware bootloader.
- `Images/`: hình ảnh minh họa dự án.
- `BOM/`: thư mục hiện đang không có tệp.
