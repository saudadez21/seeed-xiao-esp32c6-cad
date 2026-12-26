# Rebuilding the model

Run the commands from the repository root.

## Export the assembly

Use KiCad 10 with its standard 3D model libraries. These commands overwrite the
STEP and GLB files in [exports](../exports/).

```sh
kicad-cli pcb export step -f --drill-origin -o exports/XIAO-ESP32-C6.step kicad/XIAO-ESP32-C6.kicad_pcb
kicad-cli pcb export glb -f --drill-origin --include-tracks --include-zones --include-pads --include-silkscreen --include-soldermask --cut-vias-in-body --no-extra-pad-thickness --fuse-shapes -o exports/XIAO-ESP32-C6.glb kicad/XIAO-ESP32-C6.kicad_pcb
```

The GLB export prints warnings about fusing shapes. They did not leave visible
faults in the pads. `--fuse-shapes` is needed: without it, overlapping copper
flickers in 3D viewers.

## Regenerate a part

Use Python 3.13 to rebuild the shield, chip antenna, buttons and small packages.

```sh
python -m pip install cadquery-ocp-novtk==8.0.1.1.0
python scripts/parts.py
```

The script saves STEP files in [Module.3dshapes](../kicad/Module.3dshapes/).
[Export the assembly](#export-the-assembly) again to include your changes.

- `SHIELD` in [parts.py](../scripts/parts.py) sets the size of the shield. If
  you change it, update the [Shield footprint](../kicad/Module.pretty/Shield.kicad_mod)
  and its copy on the PCB.
- The antenna, button and package sizes come from the footprint names in
  Seeed's PCB.
