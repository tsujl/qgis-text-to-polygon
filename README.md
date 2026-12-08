# Text to Polygon for QGIS

**English** · [日本語](README.ja.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md)

## Overview

Place text on a QGIS map and turn its outlines into editable polygons. For example, you can place “Sendai” with a height of 100 meters on the ground, then edit the outlines with QGIS’s vertex tool.

## Key features

- Pick a point on the map or enter coordinates in a CRS of your choice.
- Choose an installed font, with support for bold, italic and multiple lines.
- Set the height in meters, choose one of nine anchor points and rotate the text. The blue preview shows where the polygons will go.

## Installation

1. On this repository’s page, choose **Code → Download ZIP**.
2. In QGIS, go to **Plugins → Manage and Install Plugins → Install from ZIP** and select the downloaded ZIP without extracting it.
3. Open **Vector → Text to Polygon → Text to Polygon**.

The panel is also available from **Plugins → Text to Polygon → Text to Polygon**. For a standalone operation with a file or temporary output, use **Processing Toolbox → Text to Polygon → Place text as polygons**.

The default anchor is **Center**. Height accepts m, km, cm, mm, ft, yd, mi and in. **Tilt** leans the outlines sideways before rotation. The empty text field shows a different greeting from a set of 50 each time you open the panel.

The interface follows the QGIS language setting. The interface is available in US English, Japanese, Spanish, French, and German. Other settings fall back to US English.

## Usage notes

Enter your text, place it, then click **Add polygon**. QGIS adds the result to a temporary layer called **Text polygons**. To keep it, right-click the layer and choose **Export → Save Features As…**, then save it as a GeoPackage or another vector format.

Height is measured over the visible outlines of all lines before rotation. The ground size stays fixed as you zoom. Positive rotation is counterclockwise from local true east. In EPSG:4326, enter longitude as X and latitude as Y. For text crossing the longitude seam, use a map CRS centered near the placement point.
