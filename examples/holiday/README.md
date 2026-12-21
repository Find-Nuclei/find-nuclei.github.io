# Holiday pictures

Two synthetic images, drawn by a script to look like fluorescence microscopy. Nothing here was
measured, so neither image states a pixel size. Made by the Find Nuclei Team, CC0.

| Store | What it is | Size |
|---|---|---|
| `christmas-tree.ome.zarr` | A Christmas tree in four channels: Fir-GFP (the tree, made of cells), Light-mCherry (string lights), Bauble-BFP (baubles, half of them also in mCherry, so they merge magenta), Star-YFP (the star). Snow is lit in YFP and BFP and merges white. | 2048×2048, 4 channels |
| `fireworks-2027.ome.zarr` | A time-lapse of fireworks in three channels whose overlaps mix into yellow, cyan, magenta and white, ending on "2027" in sparkles. | 768×768, 3 channels, 36 time points |

Both are OME-NGFF 0.4 (Zarr v2, zlib) with a 2× pyramid.

Open in the viewer, with the channel windows the pictures were drawn for:

- https://find-nuclei.github.io/?url=https%3A%2F%2Ffind-nuclei.github.io%2Fexamples%2Fholiday%2Fchristmas-tree.ome.zarr&c=0%3Aon%3A00FF00%3A150%3A3200%3A1.00%2C1%3Aon%3AFF0000%3A150%3A9000%3A1.00%2C2%3Aon%3A0060FF%3A150%3A6500%3A1.00%2C3%3Aon%3AFFD000%3A150%3A9000%3A1.00&bg=%23000000
- https://find-nuclei.github.io/?url=https%3A%2F%2Ffind-nuclei.github.io%2Fexamples%2Fholiday%2Ffireworks-2027.ome.zarr&t=9&c=0%3Aon%3AFF0000%3A100%3A9000%3A1.00%2C1%3Aon%3A00FF00%3A100%3A9000%3A1.00%2C2%3Aon%3A0060FF%3A100%3A9000%3A1.00&bg=%23000000
