from math import isfinite
from pathlib import Path

from qgis.PyQt.QtCore import QMetaType, QTimer, Qt
from qgis.PyQt.QtGui import QColor, QIcon
from qgis.PyQt.QtWidgets import (
    QAction, QCheckBox, QComboBox, QDoubleSpinBox, QFontComboBox, QFormLayout,
    QHBoxLayout, QLabel, QLineEdit, QPushButton, QTextEdit, QVBoxLayout, QWidget,
)
from qgis.core import (
    Qgis, QgsCoordinateTransform, QgsCsException, QgsFeature, QgsField, QgsPointXY,
    QgsProject, QgsVectorLayer,
)
from qgis.gui import QgsDockWidget, QgsMapToolEmitPoint, QgsProjectionSelectionWidget, QgsRubberBand

from .geometry import font_outline, place_outline


class TextToPolygon:
    def __init__(self, iface):
        self.iface = iface
        self.dock = None

    def initGui(self):
        icon = QIcon(str(Path(__file__).with_name("icon.png")))
        self.action = QAction(icon, "Text to Polygon", self.iface.mainWindow())
        self.action.triggered.connect(self.open_panel)
        self.iface.addPluginToVectorMenu("Text to Polygon", self.action)

    def open_panel(self):
        if self.dock is None:
            self.dock = PlacementPanel(self.iface)
            self.iface.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dock)
        self.dock.show()
        self.dock.raise_()

    def unload(self):
        if self.dock is not None:
            self.dock.dispose()
            self.iface.removeDockWidget(self.dock)
            self.dock.deleteLater()
        self.iface.removePluginVectorMenu("Text to Polygon", self.action)
        self.action.deleteLater()


class PlacementPanel(QgsDockWidget):
    def __init__(self, iface):
        super().__init__("Text to Polygon", iface.mainWindow())
        self.setObjectName("TextToPolygonPlacement")
        self.canvas = iface.mapCanvas()
        self.project = QgsProject.instance()
        self.layer_id = None
        self.previous_tool = None
        self.preview = QgsRubberBand(self.canvas, Qgis.GeometryType.Polygon)
        self.preview.setFillColor(QColor(0, 116, 185, 65))
        self.preview.setStrokeColor(QColor(0, 93, 156))
        self.preview.setWidth(1)
        self.picker = QgsMapToolEmitPoint(self.canvas)
        self.picker.canvasClicked.connect(self.map_clicked)
        self.picker.deactivated.connect(self.pick_deactivated)
        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.setInterval(160)
        self.timer.timeout.connect(self.refresh_preview)
        self.shape_key = None
        self.outline = None

        panel = QWidget()
        self.setWidget(panel)
        layout = QVBoxLayout(panel)
        form = QFormLayout()
        layout.addLayout(form)
        self.text = QTextEdit()
        self.text.setAcceptRichText(False)
        self.text.setPlaceholderText("仙台 / Sendai")
        self.text.setMaximumHeight(96)
        form.addRow("Text", self.text)
        self.font = QFontComboBox()
        form.addRow("Font", self.font)
        self.bold = QCheckBox("Bold")
        self.italic = QCheckBox("Italic")
        style = QHBoxLayout()
        style.addWidget(self.bold)
        style.addWidget(self.italic)
        form.addRow("Style", style)
        self.height = QDoubleSpinBox()
        self.height.setDecimals(3)
        self.height.setRange(0.001, 1_000_000)
        self.height.setValue(100)
        self.height.setSuffix(" m")
        form.addRow("Text height", self.height)
        self.angle = QDoubleSpinBox()
        self.angle.setRange(-360, 360)
        self.angle.setSuffix("°")
        self.angle.setToolTip("Counterclockwise from local east.")
        form.addRow("Rotation", self.angle)
        self.anchor = QComboBox()
        self.anchor.addItems([
            "Top left", "Top centre", "Top right", "Middle left", "Centre",
            "Middle right", "Bottom left", "Bottom centre", "Bottom right",
        ])
        self.anchor.setCurrentIndex(6)
        form.addRow("Anchor", self.anchor)
        self.crs = QgsProjectionSelectionWidget()
        self.crs.setCrs(self.canvas.mapSettings().destinationCrs())
        form.addRow("Coordinate CRS", self.crs)
        self.x = QLineEdit()
        self.y = QLineEdit()
        form.addRow("X / longitude", self.x)
        form.addRow("Y / latitude", self.y)
        self.pick = QPushButton("Pick on map")
        self.pick.setCheckable(True)
        self.pick.clicked.connect(self.toggle_picker)
        layout.addWidget(self.pick)
        self.add_button = QPushButton("Add polygon")
        self.add_button.setEnabled(False)
        self.add_button.clicked.connect(self.add_polygon)
        layout.addWidget(self.add_button)
        self.status = QLabel("Enter text and pick an anchor, or enter X and Y.")
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        layout.addStretch()

        for signal in (
            self.text.textChanged, self.font.currentFontChanged, self.bold.toggled,
            self.italic.toggled, self.height.valueChanged, self.angle.valueChanged,
            self.anchor.currentIndexChanged, self.crs.crsChanged, self.x.textChanged,
            self.y.textChanged, self.canvas.destinationCrsChanged,
        ):
            signal.connect(self.schedule_preview)
        self.visibilityChanged.connect(self.visibility_changed)

    def toggle_picker(self, active):
        if active:
            self.previous_tool = self.canvas.mapTool()
            self.canvas.setMapTool(self.picker)
        else:
            self.stop_picker()

    def stop_picker(self):
        if self.canvas.mapTool() == self.picker:
            if self.previous_tool is not None:
                self.canvas.setMapTool(self.previous_tool)
            else:
                self.canvas.unsetMapTool(self.picker)

    def pick_deactivated(self):
        self.previous_tool = None
        self.pick.setChecked(False)

    def map_clicked(self, point, button):
        if button == Qt.MouseButton.RightButton:
            self.stop_picker()
            return
        if button != Qt.MouseButton.LeftButton:
            return
        try:
            transform = QgsCoordinateTransform(
                self.canvas.mapSettings().destinationCrs(), self.crs.crs(), self.project
            )
            point = transform.transform(point)
            self.x.setText(format(point.x(), ".15g"))
            self.y.setText(format(point.y(), ".15g"))
        except QgsCsException as error:
            self.status.setText(str(error))
        finally:
            self.stop_picker()

    def schedule_preview(self, *_args):
        self.add_button.setEnabled(False)
        if self.isVisible():
            self.timer.start()

    def geometry(self, target_crs):
        text = self.text.toPlainText()
        if not text.strip() or not self.x.text().strip() or not self.y.text().strip():
            raise ValueError("Enter text and pick an anchor, or enter X and Y.")
        try:
            x, y = (float(box.text()) for box in (self.x, self.y))
        except ValueError:
            raise ValueError("Enter numeric X and Y coordinates.") from None
        if not all(isfinite(value) for value in (x, y)) or not self.crs.crs().isValid():
            raise ValueError("Enter finite coordinates and select a valid coordinate CRS.")
        font = self.font.currentFont()
        font.setBold(self.bold.isChecked())
        font.setItalic(self.italic.isChecked())
        key = (text, font.toString())
        if key != self.shape_key:
            self.outline = font_outline(text, font)
            self.shape_key = key
        return place_outline(
            self.outline, QgsPointXY(x, y), self.crs.crs(), target_crs,
            self.height.value(), self.angle.value(), self.anchor.currentIndex(),
        )

    def refresh_preview(self):
        self.preview.reset(Qgis.GeometryType.Polygon)
        self.add_button.setEnabled(False)
        try:
            geometry = self.geometry(self.canvas.mapSettings().destinationCrs())
        except (ValueError, QgsCsException) as error:
            self.status.setText(str(error))
            return
        self.preview.setToGeometry(geometry, None)
        self.add_button.setEnabled(True)
        self.status.setText("Preview ready. Add the polygon to the layer.")

    def add_polygon(self):
        layer = self.project.mapLayer(self.layer_id) if self.layer_id else None
        if layer is not None and layer.crs() != self.canvas.mapSettings().destinationCrs():
            layer = None
        new_layer = layer is None
        try:
            canvas_crs = self.canvas.mapSettings().destinationCrs()
            geometry = self.geometry(canvas_crs)
            if new_layer:
                layer = QgsVectorLayer("MultiPolygon", "Text polygons", "memory")
                layer.setCrs(canvas_crs)
                if not layer.dataProvider().addAttributes([
                    QgsField("text", QMetaType.Type.QString),
                    QgsField("font", QMetaType.Type.QString),
                    QgsField("height_m", QMetaType.Type.Double),
                    QgsField("rotation", QMetaType.Type.Double),
                    QgsField("anchor", QMetaType.Type.QString),
                    QgsField("bold", QMetaType.Type.Bool),
                    QgsField("italic", QMetaType.Type.Bool),
                ]):
                    raise ValueError("Could not create the text layer fields.")
                layer.updateFields()
            feature = QgsFeature(layer.fields())
            feature.setGeometry(geometry)
            feature.setAttributes([
                self.text.toPlainText(), self.font.currentFont().family(),
                self.height.value(), self.angle.value(), self.anchor.currentText(),
                self.bold.isChecked(), self.italic.isChecked(),
            ])
            if layer.isEditable():
                layer.beginEditCommand("Add text polygon")
                if not layer.addFeature(feature):
                    layer.destroyEditCommand()
                    raise ValueError("Could not add the text polygon.")
                layer.endEditCommand()
            elif not layer.dataProvider().addFeatures([feature])[0]:
                raise ValueError("Could not add the text polygon.")
            layer.updateExtents()
            if new_layer:
                self.project.addMapLayer(layer)
                self.layer_id = layer.id()
            layer.triggerRepaint()
            self.preview.reset(Qgis.GeometryType.Polygon)
            self.add_button.setEnabled(False)
            self.status.setText("Polygon added. Export the temporary layer to save it.")
        except (ValueError, QgsCsException) as error:
            self.status.setText(str(error))

    def visibility_changed(self, visible):
        if visible:
            self.schedule_preview()
        else:
            self.timer.stop()
            self.stop_picker()
            self.preview.reset(Qgis.GeometryType.Polygon)

    def dispose(self):
        self.visibilityChanged.disconnect(self.visibility_changed)
        self.timer.stop()
        self.stop_picker()
        self.canvas.scene().removeItem(self.preview)
