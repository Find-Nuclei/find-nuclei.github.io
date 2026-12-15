# Find Nuclei Viewer

Open the files your instruments write, in your browser: microscopy images, HCS plates and whole-slide images. 20 formats open as your instrument saved them, OME-Zarr among them. Then turn them into journal figures, slides and posters in Find Nuclei Darkroom. Nothing to convert, nothing to upload, free to use.

**Pre-release** · [Launch Viewer](https://find-nuclei.github.io) · [Open Darkroom](https://find-nuclei.github.io/?darkroom) · [Documentation](https://find-nuclei.github.io/docs/) · [Start Here: By Field](https://find-nuclei.github.io/docs/by-field.html) · [Watch Demos](https://find-nuclei.github.io/demos.html) · [Embed in Your Site](https://find-nuclei.github.io/publications.html) · [www.find-nuclei.com](https://www.find-nuclei.com)

---

## Supported Formats

20 formats, each opened as the instrument saved it, from your disk or by its address. Details and limits: [Supported Formats](https://find-nuclei.github.io/docs/guides/supported-formats.html).

### Microscopy images

| Format | What you open | Views | [Zip without compression](https://find-nuclei.github.io/docs/guides/local-files.html#zip-without-compression) |
|---|---|---|---|
| [OME-Zarr](https://find-nuclei.github.io/docs/guides/ome-zarr.html) | A folder, or its address | Images in 2D and 3D. Plates in Plate, Well and Field view | Yes, as one `.ozx` or `.zip` file |
| [OME-TIFF](https://find-nuclei.github.io/docs/guides/ome-tiff.html) | One file | Images in 2D and 3D, with Z and T | Not needed |
| [Zeiss CZI](https://find-nuclei.github.io/docs/guides/zeiss-czi.html) | One file, or a folder of one file per field | Images in 2D and 3D. Plates in Field view, and Well and Plate view up to 256 MB | Yes, one CZI per field |
| [Leica LIF](https://find-nuclei.github.io/docs/guides/leica-lif.html) | One file, every image of the project, a single `.lof` image, or an XLEF export folder | Images in 2D and 3D, with Z and T. Tile scans stitched. Lambda scans as channels | Not needed |
| [Zeiss LSM](https://find-nuclei.github.io/docs/guides/zeiss-lsm.html) | One file | Images in 2D and 3D, with Z and T. Spectral scans as channels | Not needed |
| [Nikon ND2](https://find-nuclei.github.io/docs/guides/nikon-nd2.html) | One file, every XY position | Images in 2D and 3D, with Z and T. Colour camera images as RGB | Not needed |
| [Olympus OIR](https://find-nuclei.github.io/docs/guides/olympus-oir.html) | One file, or the folder of a large image saved in parts | Images in 2D and 3D, with Z and T. Lambda scans as channels | Not needed |
| [TIFF and ImageJ](https://find-nuclei.github.io/docs/guides/tiff.html) | One file, from Fiji, ImageJ, a camera or another tool | Images in 2D and 3D. Fiji hyperstacks with Z and T | Not needed |


### High-content screening plates

| Format | What you open | Views | [Zip without compression](https://find-nuclei.github.io/docs/guides/local-files.html#zip-without-compression) |
|---|---|---|---|
| [Opera Phenix / Harmony](https://find-nuclei.github.io/docs/guides/opera-phenix-plates.html) | The measurement folder | Field view, and Well and Plate view up to 256 MB | Yes, compressed or not |
| [Yokogawa CellVoyager](https://find-nuclei.github.io/docs/guides/yokogawa-plates.html) | The measurement folder | Field view, and Well and Plate view up to 256 MB | Yes, compressed or not |
| [ImageXpress](https://find-nuclei.github.io/docs/guides/imagexpress-plates.html) | The plate folder with its `.HTD` file, or the `.HTD` address | Field view, and Well and Plate view up to 256 MB. Every Z plane, also in 3D | Yes, compressed or not |


### Whole-slide images

| Format | What you open | Views | [Zip without compression](https://find-nuclei.github.io/docs/guides/local-files.html#zip-without-compression) |
|---|---|---|---|
| [Aperio SVS](https://find-nuclei.github.io/docs/guides/aperio-svs.html) | One file | Slide in 2D | Not needed |
| [Hamamatsu NDPI](https://find-nuclei.github.io/docs/guides/hamamatsu-ndpi.html) | One file, also over 4 GB | Slide in 2D | Not needed |
| [Olympus VSI](https://find-nuclei.github.io/docs/guides/olympus-vsi.html) | The `.vsi` file with its `_name_` folder | Brightfield slides in 2D. Fluorescence, Z and T as images, also in 3D | Yes |
| [Roche Ventana BIF](https://find-nuclei.github.io/docs/guides/ventana-bif.html) | One file, also a Ventana `.tif` | Slide in 2D | Not needed |
| [Leica SCN](https://find-nuclei.github.io/docs/guides/leica-scn.html) | One file, every region | Slide in 2D | Not needed |
| [Philips TIFF](https://find-nuclei.github.io/docs/guides/philips-tiff.html) | One file | Slide in 2D | Not needed |
| [Akoya QPTIFF](https://find-nuclei.github.io/docs/guides/akoya-qptiff.html) | One file, or an inForm `.tif` export | Slide in 2D, brightfield or multiplex | Not needed |
| [3DHISTECH MRXS](https://find-nuclei.github.io/docs/guides/mrxs.html) | The `.mrxs` file with its folder | Slide in 2D | Yes |
| [DICOM WSI](https://find-nuclei.github.io/docs/guides/dicom-wsi.html) | A folder of `.dcm` files | Slide in 2D | Yes |



---

## Features

**Opening data**

- **Local files, straight from disk.** No upload and no server. Drop a file, or pick it under **Open Image**. One file opens in any browser: a `.czi`, `.lsm`, `.lif`, `.lof`, `.nd2` or `.oir`, a TIFF or OME-TIFF, a slide (`.svs`, `.ndpi`, `.bif`, `.scn`, Philips `.tiff`, `.qptiff`), or a zip of a dataset, a plate or a folder slide. Folders open in Chrome and Edge. Drop one that holds several images, of any mix of formats, and pick from the list. The data never leaves your machine. Guide: [Local Files](https://find-nuclei.github.io/docs/guides/local-files.html).
- **Remote URLs.** Anything served over HTTPS with CORS and range requests: S3, R2, GCS, Azure Blob, your own nginx. Only the parts on screen are read. Guide: [Remote URLs](https://find-nuclei.github.io/docs/guides/remote-urls.html).
- **Private storage.** A presigned link or a Bearer token opens files from your own bucket or server, read straight by your browser. Guide: [Private Images and Slides](https://find-nuclei.github.io/docs/guides/authenticated-sources.html).
- **`s3://` and `gs://` addresses.** Paste `s3://bucket/path` or `gs://bucket/path` of a public bucket and the image or plate opens, as from its https address.
- **Opera Phenix and Yokogawa CellVoyager plates.** Open an Opera Phenix plate exported by Harmony (V5 `Index.idx.xml` or V6 `Index.xml`), or a Yokogawa CellVoyager CV8000 or CV7000 measurement folder, straight from its TIFFs, by URL, `s3://`, a local folder, or a zip of the folder in any browser. Nothing is converted. Guides: [Opera Phenix Plates](https://find-nuclei.github.io/docs/guides/opera-phenix-plates.html), [Yokogawa CellVoyager Plates](https://find-nuclei.github.io/docs/guides/yokogawa-plates.html).
- **Zeiss CZI files.** Open a `.czi` from ZEN as it is, by URL, `s3://` or from your disk: Z-stacks, time series, scenes, mosaics, stored pyramids and Celldiscoverer 7 plates. Plates saved as one file per field open from a folder or a zip made without compression. Guide: [Zeiss CZI files](https://find-nuclei.github.io/docs/guides/zeiss-czi.html).
- **Zeiss LSM, Leica LIF and Nikon ND2 files.** Open them as the microscope saved them, by URL, `s3://` or from your disk. LSM files from LSM 510, 710, 780 and 880 confocals, spectral scans included. Whole LAS X projects, with tile scans stitched. ND2 files from NIS-Elements, old and new, with every XY position. Z-stacks open in 3D. Guides: [Zeiss LSM](https://find-nuclei.github.io/docs/guides/zeiss-lsm.html), [Leica LIF](https://find-nuclei.github.io/docs/guides/leica-lif.html), [Nikon ND2](https://find-nuclei.github.io/docs/guides/nikon-nd2.html).
- **Whole-slide images.** One free viewer for SVS, NDPI, VSI, BIF, SCN, MRXS, QPTIFF and DICOM WSI. Aperio, Hamamatsu, Olympus, Roche Ventana, Leica, Philips, 3DHISTECH, Akoya and DICOM slides open as the scanner saved them, with label and macro pictures. Multiplex fluorescence opens with every channel named and coloured. See the table above.
- **OME-TIFF.** Every channel, Z and time, and 3D for a Z-stack. Guide: [OME-TIFF](https://find-nuclei.github.io/docs/guides/ome-tiff.html).

- **Folders, zips and series as a gallery.** Open a folder, a zip or several files at once, of any mix of formats, and every image shows as a picture in a gallery under the image. Move to the next one in one click; each keeps its own view and annotations, and Recent keeps one card for the whole folder. Guide: [Folders, Zips and Series](https://find-nuclei.github.io/docs/guides/many-images.html).
- **Projects.** Keep slides, plates, folders, zips and links together in one project. Nothing is copied or uploaded. Guide: [Projects](https://find-nuclei.github.io/docs/guides/projects.html).
- **Photos and screenshots.** A JPEG or PNG from a microscope camera or a screen opens too. Set its scale from a line drawn over a grid or a scale bar, then measure and annotate. Guides: [Photos and Screenshots](https://find-nuclei.github.io/docs/guides/photos.html), [Set the Scale From a Line](https://find-nuclei.github.io/docs/guides/calibration.html#set-the-scale-from-a-line).

**Looking at it**

- **Full screen.** Press `F` and the image fills the screen. Channels, labels, position, the plate and the gallery float over it as panels you fold, move, widen and hide, and they stay as you left them. Guide: [Full screen](https://find-nuclei.github.io/docs/guides/full-screen.html).
- **Multi-channel display** with per-channel colour, contrast, gamma and histograms. **Keep the look** carries your colours and contrast from image to image in a folder, project or zip. Guide: [Channels](https://find-nuclei.github.io/docs/guides/channels.html).
- **Scanner colour profiles.** A slide that carries its scanner's ICC colour profile is drawn with it; one click turns it off. Guide: [ICC: colour profile](https://find-nuclei.github.io/docs/guides/channels.html#icc-colour-profile).
- **Auto-contrast from the pixel data**, percentile based (2% to 98%), one click per channel or all at once.
- **Grayscale and inverted modes.** Inverted flips the background and pixel intensity, which prints well and makes a coloured mask overlay far easier to read.
- **Z-projection**: maximum, mean and minimum, over a Z-range you choose.
- **3D.** Turn a z-stack around as a volume, one click from the flat view. Two looks: MIP for bright, sparse signal, Composite for solid shapes. Side views (XY, XZ and YZ) sit next to it, linked by one crosshair. Your channels and annotations come along, and plate fields open in 3D too. Desktop browsers with WebGPU. Guide: [3D Rendering](https://find-nuclei.github.io/docs/guides/3d-rendering.html).
- **Anatomical orientation.** When an image records it (OME-NGFF RFC-4), 3D labels the axes superior and inferior, left and right, anterior and posterior, and shows the planes the radiological way.
- **GPU rendering.** WebGL for the tiles in 2D, WebGPU for 3D, comfortable on images past 100,000 pixels a side.
- **HCS plates.** Field, Well and Plate view for 96, 384 and 1536-well screens, switched from one pill above the image, with the plate map in the side panel. Guide: [OME-Zarr Plates](https://find-nuclei.github.io/docs/guides/hcs-plates.html).

**Working with it**

- **Annotations.** Polygons, lines, points and distance measurements, with areas and lengths in real units. Auto-saved to browser storage, exportable as CSV, GeoJSON or OME-XML. Import GeoJSON, OME-XML, Aperio XML, ASAP XML and NDP.view files, and send a link that opens a slide with its annotations. Guide: [Exchanging Annotations](https://find-nuclei.github.io/docs/guides/annotation-exchange.html).
- **Segmentation labels.** Load them from inside the ZARR or attach them from a local folder or a URL. Opacity, colour modes, drag to reorder.
- **Analytics and phenotyping.** Attach a measurements table and colour objects by any column, as a continuous heatmap or one colour per category. Filter by value, and build named phenotype groups out of those filters. See it on [a plate with results](https://find-nuclei.github.io/?url=https%3A%2F%2Ffind-nuclei.github.io%2Fexamples%2Fbbbc013%2FBBBC013.zarr&analyticsUrl=https%3A%2F%2Ffind-nuclei.github.io%2Fexamples%2Fbbbc013%2FBBBC013.zarr.analytics%2F0b1e47a7-stardist-cellpose%2F&tab=labels&c=0%3Aon%3A808080%3A3%3A134%3A1.00%2C1%3Aon%3AFFFFFF%3A1%3A100%3A1.00&v=plate&w=A%2F1&f=0&zm=0.77&xy=4446%2C2322&cm=C&inv=t&bg=%23ffffff&l=ext%3Acells%2Cext%3Anuclei&lv=cells%3Acategory%3Aphenotype_class&ls=cells%3A0.5%3Afc%2Cnuclei%3A1%3Afc%3A808080).
- **Annotation templates.** Reusable bundles of colour, class label and keyboard shortcut, applied to everything you draw next.
- **Shareable deep links.** The URL tracks zoom, position, channels and Z-slice as you work, Google Maps style. With analysis results, it also keeps which masks are shown and how they are coloured. Copy it to hand someone the exact view.

**Throughout**

- **Privacy first, zero install.** Everything happens in your browser. No account, and no data sent anywhere.
- **Install it, work offline.** In Chrome and Edge, install the viewer as a desktop app and keep working with no network. Guide: [Installing and working offline](https://find-nuclei.github.io/docs/install-and-offline.html).

---

## Find Nuclei Darkroom

Figures for the journal, slides for the lab meeting and posters for the conference, made from your images in the same browser. Bring a view from the viewer, lay it out at the journal's size with true scale bars, letters, insets and a legend, and export it as PDF, TIFF, PNG, SVG or EPS, or as PowerPoint. Present a slideshow straight from the browser. Your images stay on your computer.

[Open Darkroom](https://find-nuclei.github.io/?darkroom) · [What is Darkroom](https://find-nuclei.github.io/docs/darkroom/what-is-darkroom.html) · [Make a journal figure](https://find-nuclei.github.io/docs/darkroom/) · [Presentations](https://find-nuclei.github.io/docs/darkroom/presentations.html) · [Posters](https://find-nuclei.github.io/docs/darkroom/posters.html)

---

## Documentation

Full guides at **[find-nuclei.github.io/docs](https://find-nuclei.github.io/docs/)**.

| Guide | What it covers |
|---|---|
| [Getting Started](https://find-nuclei.github.io/docs/getting-started.html) · [Start Here: By Field](https://find-nuclei.github.io/docs/by-field.html) | Open your first image, or start from your field |
| [Supported Formats](https://find-nuclei.github.io/docs/guides/supported-formats.html) · [Pixel Size and Magnification](https://find-nuclei.github.io/docs/guides/calibration.html) | Every format, and how it opens |
| [Local Files](https://find-nuclei.github.io/docs/guides/local-files.html) · [Remote URLs](https://find-nuclei.github.io/docs/guides/remote-urls.html) · [Private Images and Slides](https://find-nuclei.github.io/docs/guides/authenticated-sources.html) · [Data Server](https://find-nuclei.github.io/docs/guides/data-server.html) | Where your data lives |
| [OME-Zarr](https://find-nuclei.github.io/docs/guides/ome-zarr.html) · [OME-TIFF](https://find-nuclei.github.io/docs/guides/ome-tiff.html) · [Zeiss CZI](https://find-nuclei.github.io/docs/guides/zeiss-czi.html) · [Zeiss LSM](https://find-nuclei.github.io/docs/guides/zeiss-lsm.html) · [Leica LIF, LOF and XLEF](https://find-nuclei.github.io/docs/guides/leica-lif.html) · [Nikon ND2](https://find-nuclei.github.io/docs/guides/nikon-nd2.html) · [Olympus OIR](https://find-nuclei.github.io/docs/guides/olympus-oir.html) · [TIFF and ImageJ](https://find-nuclei.github.io/docs/guides/tiff.html) | Microscopy formats |
| [OME-Zarr Plates](https://find-nuclei.github.io/docs/guides/hcs-plates.html) · [Opera Phenix](https://find-nuclei.github.io/docs/guides/opera-phenix-plates.html) · [Yokogawa CellVoyager](https://find-nuclei.github.io/docs/guides/yokogawa-plates.html) · [ImageXpress](https://find-nuclei.github.io/docs/guides/imagexpress-plates.html) | High-content screening plates |
| [Aperio SVS](https://find-nuclei.github.io/docs/guides/aperio-svs.html) · [Hamamatsu NDPI](https://find-nuclei.github.io/docs/guides/hamamatsu-ndpi.html) · [Olympus VSI](https://find-nuclei.github.io/docs/guides/olympus-vsi.html) · [Roche Ventana BIF](https://find-nuclei.github.io/docs/guides/ventana-bif.html) · [Leica SCN](https://find-nuclei.github.io/docs/guides/leica-scn.html) · [Philips TIFF](https://find-nuclei.github.io/docs/guides/philips-tiff.html) · [Akoya QPTIFF](https://find-nuclei.github.io/docs/guides/akoya-qptiff.html) · [3DHISTECH MRXS](https://find-nuclei.github.io/docs/guides/mrxs.html) · [DICOM WSI](https://find-nuclei.github.io/docs/guides/dicom-wsi.html) | Digital pathology slides |
| [Folders, Zips and Series](https://find-nuclei.github.io/docs/guides/many-images.html) · [Projects](https://find-nuclei.github.io/docs/guides/projects.html) · [Photos and Screenshots](https://find-nuclei.github.io/docs/guides/photos.html) | Many images |
| [Channels](https://find-nuclei.github.io/docs/guides/channels.html) · [Z-Projection](https://find-nuclei.github.io/docs/guides/z-projection.html) · [Full screen](https://find-nuclei.github.io/docs/guides/full-screen.html) | Display |
| [3D Rendering](https://find-nuclei.github.io/docs/guides/3d-rendering.html) · [3D Region](https://find-nuclei.github.io/docs/guides/region.html) | 3D |
| [Labels](https://find-nuclei.github.io/docs/guides/labels.html) · [Analytics & Phenotyping](https://find-nuclei.github.io/docs/guides/analytics-phenotyping.html) · [Analytics Data Format](https://find-nuclei.github.io/docs/guides/analytics-format.html) | Segmentation and measurements |
| [Annotations](https://find-nuclei.github.io/docs/guides/annotations.html) · [Templates](https://find-nuclei.github.io/docs/guides/templates.html) · [Exchanging Annotations](https://find-nuclei.github.io/docs/guides/annotation-exchange.html) | Drawing regions, and QuPath, Visiopharm and Xenium files |
| [Sharing Views](https://find-nuclei.github.io/docs/guides/sharing.html) · [Embedding](https://find-nuclei.github.io/docs/guides/embedding.html) | Publishing |
| [What is Darkroom](https://find-nuclei.github.io/docs/darkroom/what-is-darkroom.html) · [Make a journal figure](https://find-nuclei.github.io/docs/darkroom/) · [Presentations](https://find-nuclei.github.io/docs/darkroom/presentations.html) · [Posters](https://find-nuclei.github.io/docs/darkroom/posters.html) | Figures, slides and posters |
| [Installing and working offline](https://find-nuclei.github.io/docs/install-and-offline.html) · [Keyboard Shortcuts](https://find-nuclei.github.io/docs/guides/keyboard-shortcuts.html) | The app |

---

## Live Examples

Click any link to open directly in the viewer:

| Example | Description |
|---------|-------------|
| [Plate with analysis results](https://find-nuclei.github.io/?url=https%3A%2F%2Ffind-nuclei.github.io%2Fexamples%2Fbbbc013%2FBBBC013.zarr&analyticsUrl=https%3A%2F%2Ffind-nuclei.github.io%2Fexamples%2Fbbbc013%2FBBBC013.zarr.analytics%2F0b1e47a7-stardist-cellpose%2F&tab=labels&c=0%3Aon%3A808080%3A3%3A134%3A1.00%2C1%3Aon%3AFFFFFF%3A1%3A100%3A1.00&v=plate&w=A%2F1&f=0&zm=0.77&xy=4446%2C2322&cm=C&inv=t&bg=%23ffffff&l=ext%3Acells%2Cext%3Anuclei&lv=cells%3Acategory%3Aphenotype_class&ls=cells%3A0.5%3Afc%2Cnuclei%3A1%3Afc%3A808080) | BBBC013, 96 wells: cells coloured by phenotype, nuclei on top, a measurement table behind every mask. [Guide](https://find-nuclei.github.io/docs/guides/example-plate-results.html) |
| [Zebrafish lateral line in 3D](https://find-nuclei.github.io/?url=https%3A%2F%2Flivingobjects.ebi.ac.uk%2Fidr%2Fzarr%2Fv0.4%2Fidr0079A%2Fidr0079_images.zarr&c=0%3Aon%3A00FF00%3A5%3A200%3A1.00%2C1%3Aon%3AFF0000%3A10%3A160%3A1.00&mode=3d&rm=composite&cam=25%2C-20%2C1.7) | 3D, membranes and nuclei, with side views. [Guide](https://find-nuclei.github.io/docs/guides/3d-rendering.html) |
| [Neurons in marmoset visual cortex, in 3D](https://find-nuclei.github.io/?url=https%3A%2F%2Fome-zarr-scivis.s3.us-east-1.amazonaws.com%2Fv0.5%2F96x2%2Fmarmoset_neurons.ome.zarr&c=0%3Aon%3A00FF00%3A10%3A140%3A1.00&mode=3d&rm=mip&cam=20%2C-25%2C1.4) | 3D, maximum intensity projection of GFP neurons |
| [Cerebral aneurysm, in 3D](https://find-nuclei.github.io/?url=https%3A%2F%2Fome-zarr-scivis.s3.us-east-1.amazonaws.com%2Fv0.5%2F96x2%2Faneurism.ome.zarr&mode=3d&rm=composite&cam=30%2C-20%2C1.7) | 3D, rotational angiography in Composite |
| [Nuclear segmentation, labels on](https://find-nuclei.github.io/?url=https://livingobjects.ebi.ac.uk/idr/zarr/v0.4/idr0062A/6001240.zarr&tab=labels&l=src0_0) | Image plus its segmentation mask, coloured per object |
| [Chicken Embryo MIP](https://find-nuclei.github.io/?url=https%3A%2F%2Flivingobjects.ebi.ac.uk%2Fidr%2Fzarr%2Fv0.5%2Fidr0066%2FExpD_chicken_embryo_MIP.ome.zarr&z=0&channels=0%3Aon%3AFFFFFF%3A0%3A90&zoom=-3.52&center=3255%2C4489) | v0.5 sharded, single channel |
| [Zebrafish Lateral Line](https://find-nuclei.github.io/?url=https%3A%2F%2Flivingobjects.ebi.ac.uk%2Fidr%2Fzarr%2Fv0.4%2Fidr0079A%2Fidr0079_images.zarr&z=71&channels=0%3Aon%3A00FF00%3A8%3A90%2C1%3Aon%3AFF0000%3A7%3A80&zoom=-0.57&center=792%2C394) | 3D multi-channel with labels |
| [HCS Plate 190129](https://find-nuclei.github.io/?url=https%3A%2F%2Flivingobjects.ebi.ac.uk%2Fidr%2Fzarr%2Fv0.5%2Fidr0090%2F190129.zarr&z=15&channels=0%3Aoff%3AFFFFFF%3A617%3A1676%2C1%3Aon%3A0000FF%3A403%3A441%2C2%3Aoff%3A00FF00%3A109%3A148%2C3%3Aon%3AFF0000%3A113%3A254%2C4%3Aon%3A00FF00%3A132%3A720&zoom=-1.38&center=1024%2C1022) | v0.5 multi-well plate, 5 channels |
| [HCS Plate 9512](https://find-nuclei.github.io/?url=https%3A%2F%2Flivingobjects.ebi.ac.uk%2Fidr%2Fzarr%2Fv0.4%2Fidr0072B%2F9512.zarr&z=0&channels=0%3Aon%3A00FF00%3A24%3A1835%2C1%3Aon%3A0000FF%3A6%3A843&zoom=-0.38&center=673%2C509) | v0.4 multi-well plate, 2 channels |
| [Large Image 9822152](https://find-nuclei.github.io/?url=https%3A%2F%2Flivingobjects.ebi.ac.uk%2Fidr%2Fzarr%2Fv0.4%2Fidr0083A%2F9822152.zarr&z=0&channels=0%3Aon%3Affffff%3A0%3A5193&zoom=-7.08&center=72192%2C46592) | 144K×93K pixels, multi-resolution |
| [RGB Image 9798462](https://find-nuclei.github.io/?url=https%3A%2F%2Flivingobjects.ebi.ac.uk%2Fidr%2Fzarr%2Fv0.4%2Fidr0073A%2F9798462.zarr&z=0&channels=0%3Aon%3AFF0000%3A91%3A246%2C1%3Aon%3A00FF00%3A85%3A246%2C2%3Aon%3A0000FF%3A101%3A246&zoom=-4.39&center=10558%2C8217) | 3-channel RGB, 21K×16K |

BBBC013 is hosted here, in [`examples/`](examples/), with our segmentation and measurements. Images from the [Broad Bioimage Benchmark Collection](https://bbbc.broadinstitute.org/BBBC013) (CC BY 3.0, Ilya Ravkin; Ljosa et al., *Nature Methods* 2012).

The marmoset neurons and the aneurysm come from [OME-Zarr Open SciVis Datasets](https://github.com/InsightSoftwareConsortium/OMEZarrOpenSciVisDatasets) (McCormick 2025, [doi:10.5281/zenodo.17495294](https://doi.org/10.5281/zenodo.17495294), CC BY 4.0), courtesy of Frederick Federer (Moran Eye Institute, University of Utah) and of volvis.org and Philips Research, Hamburg.

The other datasets come from the [Image Data Resource (IDR)](https://idr.openmicroscopy.org/), read straight from its public bucket. Nothing is copied or re-hosted.

---

## Embeddable Viewer for Publications

Embed an interactive image viewer in any web page with two lines of HTML:

```html
<script src="https://find-nuclei.github.io/embed/v1/viewer.js"></script>

<find-nuclei-viewer
  url="https://livingobjects.ebi.ac.uk/idr/zarr/v0.4/idr0062A/6001240.zarr"
  labels="on"
  width="100%"
  height="500"
></find-nuclei-viewer>
```

No iframe, no build step, no framework required. Works in any CMS (WordPress, Drupal, Ghost, PubPub) and inside a shadow root.

In a MyST article (Curvenote journals such as *Elemental Microscopy*), use the widget module. Every key is an attribute of the viewer:

```markdown
:::{any:bundle} https://find-nuclei.github.io/embed/v1/widget.mjs
{
  "url": "https://nyu1.osn.mghpcc.org/barkley-replication/nuclei_mosaic.zarr",
  "channels": "0:on:FFFFFF:0:240",
  "x": 2115, "y": 1688, "zoom": -1.9,
  "height": "500"
}
:::
```

- [Live Demo](https://find-nuclei.github.io/publications.html): see it in action with IDR datasets and a 1M-nuclei mosaic
- [MyST and Shadow DOM](https://find-nuclei.github.io/publications/myst-embed.html): the widget, the element in a shadow root, and the iframe fallback, side by side
- [Embedding Guide](https://find-nuclei.github.io/docs/guides/embedding.html): full attribute reference and examples

---

## By Field

Where to start for your work:

- **Light microscopy:** Zeiss CZI and LSM, Leica LIF, Nikon ND2, Olympus OIR, TIFF from Fiji. [For light microscopy](https://find-nuclei.github.io/docs/by-field.html#light-microscopy)
- **Digital pathology:** whole slides from Aperio, Hamamatsu, Olympus, Roche Ventana, Leica, Philips, 3DHISTECH, Akoya and DICOM scanners. [For digital pathology](https://find-nuclei.github.io/docs/by-field.html#digital-pathology)
- **High-content screening:** Opera Phenix, Yokogawa CellVoyager, ImageXpress and OME-Zarr plates, with your measurements and phenotypes on the cells. [For screening](https://find-nuclei.github.io/docs/by-field.html#high-content-screening)
- **Imaging core facilities:** one viewer for every microscope in the facility, in any browser. [For core facilities](https://find-nuclei.github.io/docs/by-field.html#imaging-core-facilities)
- **Publishing and open data:** a link for every image in your paper, or the viewer inside your article. [For open data](https://find-nuclei.github.io/docs/by-field.html#publishing-and-open-data)

---

## Requirements

- **Formats:** every format in the [table above](#supported-formats) opens without conversion. OME-Zarr (OME-NGFF) opens in v0.3, v0.4, v0.5 and v0.6, sharded stores and `bioformats2raw` layouts included.
- **Any modern browser** for remote URLs, including Firefox and Safari.
- **Any modern browser** for a dataset zipped into a single `.ozx` or `.zip` file, opened in place with nothing unpacked.
- **Chrome or Edge** to open a dataset *folder* from disk.
- **3D:** a desktop browser with WebGPU, and an image with more than one Z plane. It opens from a URL, a local folder (Chrome and Edge), an `.ozx` or `.zip` file, or a token-protected store.

---

## Privacy

All data is processed locally in your browser. No files are uploaded to any server.

---

## Citation

If you use the viewer in a publication, cite it as:

> Find Nuclei (2026). Find Nuclei Viewer, release 2026-12-14. https://find-nuclei.github.io

The machine-readable form is [CITATION.cff](CITATION.cff); GitHub's "Cite this repository" button reads it.

---

## License

Copyright (c) 2026 Find Nuclei. All rights reserved.

The Find Nuclei Viewer is free to use under the [Terms of Use](https://find-nuclei.github.io/terms.html). It is proprietary software: its source code is not public, and the built files here may not be copied, modified, or redistributed except as the Terms of Use allow.

The JSON Schemas in [`schemas/`](schemas/) are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), so anyone can read, validate, and write files in these formats. See [`schemas/LICENSE`](schemas/LICENSE).

For licensing inquiries: info@find-nuclei.com

---

## Contact

- **GitHub:** [Find-Nuclei/find-nuclei.github.io](https://github.com/Find-Nuclei/find-nuclei.github.io)
- **Issues:** [Report a bug](https://github.com/Find-Nuclei/find-nuclei.github.io/issues)
- **Bluesky:** [@find-nuclei.com](https://bsky.app/profile/find-nuclei.com)
- **Email:** info@find-nuclei.com
