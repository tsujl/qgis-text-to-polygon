# Text to Polygon for QGIS

[日本語](README.md)

Place text on a QGIS map and turn the letters into editable polygons. For example, you can place “Sendai” on the map with a ground height of 100 metres, then edit its vertices like any other polygon.

## Install

Download the [plugin ZIP](https://github.com/tsujl/qgis-text-to-polygon/raw/refs/heads/main/text_to_polygon.zip). In QGIS, open **Plugins → Manage and Install Plugins → Install from ZIP** and select the file.

## Place text

1. Open **Vector → Text to Polygon → Text to Polygon**. Enter your text, choose a font, and set the height in metres.
2. Select **Pick on map** and click where you want to place the text. To place it by coordinates, select the **Coordinate CRS** and enter X and Y. In EPSG:4326, X is longitude and Y is latitude.
3. Use the blue preview to check the position and angle. Click **Add polygon** to add the text to the temporary **Text polygons** layer. To keep it, right-click the layer and choose **Export → Save Features As…**, then save it as a GeoPackage or another vector format.

The height is measured from the bottom to the top of the visible text before rotation, across all lines. Zooming keeps the ground size fixed. Use **Anchor** to choose which part of the text lines up with the point you picked. For example, **Centre** places the centre of the text there. Positive rotation angles turn counterclockwise from true east.

The font list comes from the fonts installed on your computer. Choose a font with outlines for the characters you enter. If the text crosses the longitude seam, set the map CRS to a projected coordinate system centred near the placement point.
