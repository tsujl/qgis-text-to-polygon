from qgis.PyQt.QtCore import QMetaType
from qgis.PyQt.QtGui import QFont, QIcon
from qgis.core import (
    QgsCsException, QgsFeature, QgsFeatureSink, QgsField, QgsFields,
    QgsProcessingAlgorithm, QgsProcessingException, QgsProcessingParameterEnum,
    QgsProcessingParameterFeatureSink, QgsProcessingParameterNumber,
    QgsProcessingParameterPoint, QgsProcessingParameterString,
    QgsProcessingProvider, QgsWkbTypes,
)

from .geometry import font_outline, place_outline
from .i18n import tr
from .options import ANCHORS, CENTRE, ICON_PATH, METRES_PER_UNIT, default_font


class TextPolygonProvider(QgsProcessingProvider):
    def id(self):
        return "texttopolygon"

    def name(self):
        return tr("Text to Polygon")

    def icon(self):
        return QIcon(ICON_PATH)

    def loadAlgorithms(self):
        self.addAlgorithm(TextPolygonAlgorithm())


class TextPolygonAlgorithm(QgsProcessingAlgorithm):
    def name(self):
        return "placetext"

    def displayName(self):
        return tr("Place text as polygons")

    def icon(self):
        return QIcon(ICON_PATH)

    def shortHelpString(self):
        return tr(
            "Convert text into a polygon feature at a point. Pick the point on the "
            "map or enter coordinates with a CRS. Height is measured before rotation. "
            "Positive rotation is counterclockwise from local east. Positive tilt "
            "leans the text to the right before rotation."
        )

    def createInstance(self):
        return TextPolygonAlgorithm()

    def initAlgorithm(self, configuration=None):
        self.addParameter(QgsProcessingParameterString("TEXT", tr("Text"), multiLine=True))
        self.addParameter(QgsProcessingParameterPoint("POINT", tr("Placement point")))
        self.addParameter(QgsProcessingParameterString("FONT", tr("Font family"), optional=True))
        self.addParameter(QgsProcessingParameterNumber(
            "HEIGHT", tr("Text height"), QgsProcessingParameterNumber.Type.Double, 100, minValue=0
        ))
        self.addParameter(QgsProcessingParameterEnum("UNIT", tr("Height unit"), list(METRES_PER_UNIT), defaultValue=0))
        self.addParameter(QgsProcessingParameterEnum("ANCHOR", tr("Anchor"), [tr(anchor) for anchor in ANCHORS], defaultValue=CENTRE))
        self.addParameter(QgsProcessingParameterNumber(
            "ROTATION", tr("Rotation (degrees)"), QgsProcessingParameterNumber.Type.Double, 0, minValue=-360, maxValue=360
        ))
        self.addParameter(QgsProcessingParameterNumber(
            "TILT", tr("Tilt (degrees)"), QgsProcessingParameterNumber.Type.Double, 0, minValue=-60, maxValue=60
        ))
        self.addParameter(QgsProcessingParameterFeatureSink("OUTPUT", tr("Text polygons")))

    def processAlgorithm(self, parameters, context, feedback):
        text = self.parameterAsString(parameters, "TEXT", context)
        family = self.parameterAsString(parameters, "FONT", context).strip()
        font = QFont(family) if family else default_font()
        crs = self.parameterAsPointCrs(parameters, "POINT", context)
        point = self.parameterAsPoint(parameters, "POINT", context)
        unit = list(METRES_PER_UNIT)[self.parameterAsEnum(parameters, "UNIT", context)]
        height = self.parameterAsDouble(parameters, "HEIGHT", context) * METRES_PER_UNIT[unit]
        anchor = self.parameterAsEnum(parameters, "ANCHOR", context)
        angle = self.parameterAsDouble(parameters, "ROTATION", context)
        tilt = self.parameterAsDouble(parameters, "TILT", context)
        try:
            geometry = place_outline(
                font_outline(text, font), point, crs, crs, height, angle, anchor,
                tilt=tilt, transform_context=context.transformContext(),
            )
        except (ValueError, QgsCsException) as error:
            raise QgsProcessingException(str(error)) from error

        fields = QgsFields()
        fields.append(QgsField("text", QMetaType.Type.QString))
        fields.append(QgsField("height_m", QMetaType.Type.Double))
        fields.append(QgsField("rotation", QMetaType.Type.Double))
        fields.append(QgsField("tilt", QMetaType.Type.Double))
        fields.append(QgsField("anchor", QMetaType.Type.QString))
        sink, destination = self.parameterAsSink(
            parameters, "OUTPUT", context, fields, QgsWkbTypes.Type.MultiPolygon, crs
        )
        if sink is None:
            raise QgsProcessingException(self.invalidSinkError(parameters, "OUTPUT"))

        feature = QgsFeature(fields)
        feature.setGeometry(geometry)
        feature.setAttributes([text, height, angle, tilt, ANCHORS[anchor]])
        if not sink.addFeature(feature, QgsFeatureSink.Flag.FastInsert):
            raise QgsProcessingException(self.writeFeatureError(sink, parameters, "OUTPUT"))
        sink.finalize()
        return {"OUTPUT": destination}
