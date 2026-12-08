# Text to Polygon for QGIS

[English](README.md) · [日本語](README.ja.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md)

## Descripción

Coloca texto en el mapa y convierte los contornos de las letras en polígonos editables. Por ejemplo, puedes colocar «Sendai» con una altura de 100 metros sobre el terreno y editar sus vértices en QGIS.

## Funciones principales

- Marca un punto en el mapa o introduce sus coordenadas en el SRC que elijas.
- Usa las fuentes instaladas en tu equipo, con negrita, cursiva y varias líneas de texto.
- Define la altura en metros, elige uno de nueve puntos de anclaje y gira el texto. La vista previa azul muestra el resultado.

## Instalación

1. En GitHub, selecciona **Code → Download ZIP**.
2. En QGIS, abre **Complementos → Administrar e instalar complementos → Instalar a partir de ZIP** y selecciona el archivo descargado sin descomprimirlo.
3. Abre **Vectorial → Text to Polygon → Text to Polygon**.

También puedes abrir el panel desde **Complementos → Text to Polygon → Text to Polygon**. En la **Caja de herramientas de procesos**, busca **Place text as polygons**.

El anclaje inicial es el centro. Puedes elegir m, km, cm, mm, ft, yd, mi o in como unidad de altura. **Tilt** inclina el texto lateralmente antes de girarlo. Al abrir el panel, el campo vacío muestra un saludo de entre 50 idiomas.

## Uso y notas

Escribe el texto, colócalo y pulsa **Add polygon**. El resultado se añade a la capa temporal **Text polygons**. Para conservarlo, haz clic derecho en la capa y elige **Exportar → Guardar objetos como…**. Puedes usar GeoPackage u otro formato vectorial.

La altura se mide sobre los contornos visibles de todas las líneas antes de la rotación. La escala del mapa no cambia el tamaño sobre el terreno. Los ángulos positivos giran en sentido antihorario desde el este geográfico local. En EPSG:4326, X es la longitud e Y es la latitud. Si el texto cruza la discontinuidad de longitud, usa un SRC de mapa centrado cerca del punto de colocación.
