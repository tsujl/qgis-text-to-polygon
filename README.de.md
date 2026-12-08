# Text to Polygon for QGIS

[English](README.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch**

## Überblick

Platzieren Sie Text auf der Karte und wandeln Sie die Buchstabenumrisse in bearbeitbare Polygone um. Sie können beispielsweise „Sendai“ mit einer Höhe von 100 Metern am Boden platzieren und die Stützpunkte in QGIS bearbeiten.

## Funktionen

- Wählen Sie einen Punkt auf der Karte oder geben Sie Koordinaten in einem KBS Ihrer Wahl ein.
- Verwenden Sie installierte Schriftarten. Fett- und Kursivschrift sowie mehrzeiliger Text werden unterstützt.
- Legen Sie die Höhe in Metern fest, wählen Sie einen von neun Ankerpunkten und drehen Sie den Text. Die blaue Vorschau zeigt seine Position.

## Installation

1. Wählen Sie auf GitHub **Code → Download ZIP**.
2. Öffnen Sie in QGIS **Erweiterungen → Erweiterungen verwalten und installieren → Aus ZIP installieren**. Wählen Sie die heruntergeladene ZIP-Datei, ohne sie zu entpacken.
3. Öffnen Sie **Vektor → Text to Polygon → Text to Polygon**.

Das Bedienfeld ist auch unter **Erweiterungen → Text to Polygon → Text to Polygon** verfügbar. Suchen Sie in der **Verarbeitungswerkzeugkiste** nach **Place text as polygons**.

Der Standardanker ist die Mitte. Die Höhe kann in m, km, cm, mm, ft, yd, mi oder in angegeben werden. **Tilt** neigt die Schrift vor dem Drehen seitlich. Beim Öffnen zeigt das leere Textfeld eine Begrüßung aus 50 Sprachen.

## Anwendung und Hinweise

Geben Sie den Text ein, platzieren Sie ihn und klicken Sie auf **Add polygon**. Das Ergebnis erscheint im temporären Layer **Text polygons**. Um es zu behalten, klicken Sie mit der rechten Maustaste auf den Layer und wählen Sie **Exportieren → Objekte speichern als…**. Speichern Sie die Daten als GeoPackage oder in einem anderen Vektorformat.

Die Höhe wird über die sichtbaren Umrisse aller Zeilen vor der Drehung gemessen. Beim Zoomen bleibt die Größe am Boden gleich. Positive Winkel drehen den Text ausgehend von der lokalen geografischen Ostrichtung gegen den Uhrzeigersinn. In EPSG:4326 ist X der Längengrad und Y der Breitengrad. Wenn der Text die Längengradsprunglinie überquert, verwenden Sie ein Karten-KBS, dessen Zentrum nahe am Platzierungspunkt liegt.
