# Material Design Icons

A collection of icons following Google's Material Design guidelines. This package provides SVG and PNG versions of the icons in various sizes.

## Overview

Material Design Icons is a comprehensive icon set with **1650+ icons** available in both scalable vector (SVG) and raster (PNG) formats. The icons are extracted from the Material Design Icons webfont and provided in multiple resolutions for various use cases.

## Author

**Lenik** <materialdesignicons@bodz.net>

## License

GPL-2+ (GNU General Public License version 2 or later)

Copyright © 2026

## Building

To build the SVG and PNG icons from the webfont:

```bash
make
```

This will:
1. Extract SVG icons from the webfont file into `orig/svg/`
2. Generate PNG versions in `data/png/` at multiple sizes (16x16, 24x24, 48x48, 64x64, 128x128, 256x256)

### Directory layout

```
materialdesignicons/
├── orig/
│   ├── materialdesignicons-webfont.svg
│   └── svg/
├── data/
│   └── png/
├── debian/
└── meson.build
```

### Prerequisites

- `svgfont` - for extracting SVG icons from the webfont
- `svg2assets` - for generating PNG assets from SVG files
- Material Design Icons webfont (installed at `/usr/share/fonts/svg/materialdesignicons-webfont/`)

## Installation

### Standard Installation

To install the icons to the default location (`/usr/share/materialdesignicons`):

```bash
make install
```

### Custom Installation Path

To install to a custom location:

```bash
make install PKGDATADIR=/custom/path
```

### Staging Directory (for Packaging)

To install to a staging directory (useful for Debian packaging):

```bash
make install DESTDIR=/path/to/staging
```

## Icon Formats

The package provides icons in the following formats:

- **SVG**: Scalable vector icons in `orig/svg/`
  - Perfect for web applications and scalable graphics
  - Single file per icon (e.g., `account.svg`, `home.svg`)

- **PNG**: Raster icons in multiple sizes:
  - `16x16` - Small icons for toolbars and compact UIs
  - `24x24` - Standard size for most applications
  - `48x48` - Medium size for desktop applications
  - `64x64` - Large icons for high-DPI displays
  - `128x128` - Extra large icons
  - `256x256` - Maximum size for detailed displays

## Usage

After installation, icons are available at:

- **SVG**: `$(PKGDATADIR)/svg/`
- **PNG**: `$(PKGDATADIR)/png/{size}/`

### Example

```bash
# Access SVG icon
/usr/share/materialdesignicons/svg/account.svg

# Access PNG icon (24x24)
/usr/share/materialdesignicons/png/24x24/account.png
```

## Icon Reference

See [`claude.md`](claude.md) for a complete list of all 1650+ available glyphs.

## Debian Packaging

This package includes Debian packaging files in the `debian/` directory:

- `control` - Package metadata
- `copyright` - License and copyright information
- `changelog` - Package changelog
- `rules` - Build rules

To build a Debian package:

```bash
dpkg-buildpackage -us -uc
```

## Repository

GitHub: https://github.com/lenik/materialdesignicons

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.
