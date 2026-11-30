# Liberation Sans

The font of Darkroom's exports: embedded in PDFs and drawn into the pictures of pages (TIFF,
PNG). It has Arial's widths, so text wraps as on the canvas, and it holds Latin Extended, so
letters outside WinAnsi are written as they are. jsPDF embeds only the glyphs a PDF uses.

- Source: https://github.com/liberationfonts/liberation-fonts/releases, release 2.1.5
  (`liberation-fonts-ttf-2.1.5.tar.gz`, SHA-256
  `7191c669bf38899f73a2094ed00f7b800553364f90e2637010a69c0e268f25d0`).
- `LiberationSans-Regular.ttf`, 410,712 bytes, SHA-256
  `76d04c18ea243f426b7de1f3ad208e927008f961dc5945e5aad352d0dfde8ee8`.
- `LiberationSans-Bold.ttf`, 414,456 bytes, SHA-256
  `788abee4c806d660e8aee46689dd8540cd4bb98da03dcc9d171ce3efd99a9173`.
- `LiberationSans-Italic.ttf`, 415,816 bytes, SHA-256
  `e5bae5c4cde31f22142753855f4f8fb86da6ff39955ed3c0a11248b0d16948b0` (added 2026-11-30, for italic words).
- `LiberationSans-BoldItalic.ttf`, 408,996 bytes, SHA-256
  `698da70fc191cc5f33ad4d6d3fe830fe4624b898ea2e3169955928b7c491f1ee` (added 2026-11-30).
- Licence: SIL Open Font License 1.1, in `LICENSE`, which travels with the font.

Loaded only when a file is exported (`src/export/fonts.ts`), from the page's own origin. A copy
of the platform's files for the dev page; a host serves its own (`EditorImages.fontUrl`).
