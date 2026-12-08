from math import cos, isfinite, radians, sin, tan

from qgis.PyQt.QtCore import QPointF, Qt
from qgis.PyQt.QtGui import QFont, QFontMetricsF, QPainterPath
from qgis.core import (
    QgsCoordinateReferenceSystem, QgsCoordinateTransform, QgsGeometry,
    QgsPointXY, QgsProject,
)


from .i18n import tr


def font_outline(text, font):
    """Return the filled outline in font pixels, including interior rings."""
    font = QFont(font)
    font.setPixelSize(256)
    line_spacing = QFontMetricsF(font).lineSpacing()
    path = QPainterPath()
    path.setFillRule(Qt.FillRule.WindingFill)
    for index, line in enumerate(text.splitlines()):
        path.addText(QPointF(0, index * line_spacing), font, line.expandtabs(4))

    # Node the contour linework, then keep faces filled by the font's
    # winding rule. This handles both counters and overlapping strokes.
    flat_path = QPainterPath()
    flat_path.setFillRule(Qt.FillRule.WindingFill)
    contours = []
    for ring in path.toSubpathPolygons():
        if len(ring) < 3:
            continue
        flat_path.addPolygon(ring)
        flat_path.closeSubpath()
        points = [QgsPointXY(point.x(), -point.y()) for point in ring]
        if points[0] != points[-1]:
            points.append(points[0])
        contours.append(QgsGeometry.fromPolylineXY(points))

    faces = QgsGeometry.polygonize([QgsGeometry.unaryUnion(contours)])
    filled = []
    for face in faces.asGeometryCollection():
        sample = face.pointOnSurface().asPoint()
        if flat_path.contains(QPointF(sample.x(), -sample.y())):
            filled.append(face)
    if not filled:
        raise ValueError(tr("The text has no drawable font outlines."))
    outline = QgsGeometry.unaryUnion(filled)
    if outline.isEmpty() or not outline.isGeosValid():
        raise ValueError(tr("Could not construct a valid font outline."))
    outline.convertToMultiType()
    return outline


def place_outline(outline, origin, source_crs, target_crs, height, angle, anchor,
                  tilt=0, transform_context=None):
    if not isfinite(height) or height <= 0:
        raise ValueError(tr("Text height must be positive."))
    if not isfinite(angle) or not -60 <= tilt <= 60:
        raise ValueError(tr("Enter a finite rotation and a tilt between −60° and 60°."))
    if not source_crs.isValid() or not target_crs.isValid():
        raise ValueError(tr("Select a valid coordinate system."))
    if transform_context is None:
        transform_context = QgsProject.instance().transformContext()
    wgs84 = QgsCoordinateReferenceSystem("EPSG:4326")
    if source_crs.isGeographic() and not (-180 <= origin.x() <= 180 and
                                          -90 <= origin.y() <= 90):
        raise ValueError(tr("Enter longitude between −180 and 180 and latitude between −90 and 90."))
    lon_lat = QgsCoordinateTransform(source_crs, wgs84, transform_context).transform(origin)
    if not all(isfinite(value) for value in (lon_lat.x(), lon_lat.y())):
        raise ValueError(tr("The origin is outside the coordinate system."))
    local_crs = QgsCoordinateReferenceSystem()
    if not local_crs.createFromProj(
        f"+proj=aeqd +lat_0={lon_lat.y():.14f} +lon_0={lon_lat.x():.14f} "
        "+datum=WGS84 +units=m +type=crs"
    ):
        raise ValueError(tr("Could not create a local meter-based coordinate system."))

    bounds = outline.boundingBox()
    x0 = [bounds.xMinimum(), bounds.center().x(), bounds.xMaximum()][anchor % 3]
    y0 = [bounds.yMaximum(), bounds.center().y(), bounds.yMinimum()][anchor // 3]
    # The requested height is the visible bounding box before rotation.
    scale = height / bounds.height()
    cosine, sine = cos(radians(angle)), sin(radians(angle))

    shear = tan(radians(tilt))

    polygons = []
    for polygon in outline.asMultiPolygon():
        rings = []
        for ring in polygon:
            points = []
            for point in ring:
                x = (point.x() - x0) * scale
                y = (point.y() - y0) * scale
                x += y * shear
                points.append(QgsPointXY(x * cosine - y * sine, x * sine + y * cosine))
            rings.append(points)
        polygons.append(rings)
    geometry = QgsGeometry.fromMultiPolygonXY(polygons)
    geometry.transform(QgsCoordinateTransform(local_crs, target_crs, transform_context))
    if target_crs.isGeographic() and geometry.boundingBox().width() >= 180:
        raise ValueError(tr("The text crosses the longitude seam. Use a projected CRS centered near the origin."))
    if geometry.isEmpty() or not geometry.isGeosValid():
        raise ValueError(tr("The text does not form a valid polygon in the map CRS at this location."))
    return geometry
