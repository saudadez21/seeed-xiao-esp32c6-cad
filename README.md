# Seeed Studio XIAO ESP32C6 CAD Model

An unofficial CAD model of the Seeed Studio XIAO ESP32C6 for enclosure design,
mechanical integration and rendering.

[STEP for CAD](exports/XIAO-ESP32-C6.step) /
[GLB for 3D viewers](exports/XIAO-ESP32-C6.glb) /
[KiCad source](kicad/) /
[Rebuild guide](docs/rebuild.md)

| Top                                           | Bottom                                      |
| --------------------------------------------- | ------------------------------------------- |
| ![Shield, USB-C and antennas](docs/top.png)   | ![Pads and board markings](docs/bottom.png) |

## Dimensions

| Feature        | Model dimensions (mm)                 |
| -------------- | ------------------------------------- |
| Overall        | 22.47 x 17.78 x 4.5                   |
| PCB            | 20.95 x 17.78 x 1.2                   |
| Pin holes      | 2.54 pitch, 15.24 between rows        |
| Shield         | 10.50 x 12.65 x 2.10                  |
| USB-C overhang | 1.37 past the PCB edge                |

Length, thickness and shield height were checked with calipers on one board.
Check critical clearances on yours before making an enclosure.

## Editing in KiCad

Open the [PCB](kicad/XIAO-ESP32-C6.kicad_pcb) in KiCad 10 with the standard 3D
libraries installed. Press Alt+3 to view the assembly.

This copy was changed for modeling. **Do not use this PCB for fabrication.**

## License

This repository is shared under [CC BY-SA 4.0](LICENSE).

The board is adapted from
[XIAO ESP32C6 v1.0](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32C6/XIAO_ESP32_C6_v1.0_SCH&PCB_260114.zip)
by Seeed Studio, which marks the design CC BY-SA 4.0 on its schematic sheets.
Changes from the original:

- Added a shield and 3D models for the parts that had none.
- Set the layer thicknesses to the values written in Seeed's file, and the
  board colors to match the product.
- Merged the overlapping copper of each pin pad and marked the edge holes as
  castellated.
- Thickened the fill of the logo, hid one reference label, and removed the
  notes outside the board and the drawing layers.

The exports include models from the
[KiCad libraries](https://www.kicad.org/libraries/license/).

## References

- Seeed Studio [XIAO ESP32C6 wiki](https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/)
  and [product photo](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32C6/img/xiaoc6.jpg).
