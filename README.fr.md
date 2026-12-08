# Text to Polygon for QGIS

[English](README.md) · [日本語](README.ja.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md)

## Présentation

Placez du texte sur la carte et transformez le contour des lettres en polygones modifiables. Vous pouvez, par exemple, placer « Sendai » avec une hauteur de 100 mètres au sol, puis modifier les sommets dans QGIS.

## Fonctions principales

- Cliquez sur la carte ou saisissez les coordonnées dans le SCR de votre choix.
- Utilisez les polices installées sur votre ordinateur, avec du texte en gras, en italique ou sur plusieurs lignes.
- Réglez la hauteur en mètres, choisissez l’un des neuf points d’ancrage et faites pivoter le texte. L’aperçu bleu indique sa position.

## Installation

1. Sur GitHub, choisissez **Code → Download ZIP**.
2. Dans QGIS, ouvrez **Extensions → Installer/Gérer les extensions → Installer depuis un ZIP** et sélectionnez le fichier téléchargé sans le décompresser.
3. Ouvrez **Vecteur → Text to Polygon → Text to Polygon**.

Le panneau est également accessible depuis **Extensions → Text to Polygon → Text to Polygon**. Dans la **Boîte à outils de traitements**, recherchez **Place text as polygons**.

Le point d’ancrage par défaut est le centre. La hauteur accepte les unités m, km, cm, mm, ft, yd, mi et in. **Tilt** incline le texte latéralement avant la rotation. À l’ouverture du panneau, le champ vide affiche une salutation choisie parmi 50 langues.

## Utilisation et précisions

Saisissez le texte, placez-le, puis cliquez sur **Add polygon**. Le résultat est ajouté à la couche temporaire **Text polygons**. Pour le conserver, faites un clic droit sur la couche et choisissez **Exporter → Sauvegarder les entités sous…**, puis enregistrez-les dans un GeoPackage ou un autre format vectoriel.

La hauteur correspond à l’étendue verticale des contours visibles de toutes les lignes avant rotation. Le zoom ne change pas la taille au sol. Les angles positifs tournent dans le sens inverse des aiguilles d’une montre à partir de l’est géographique local. Dans EPSG:4326, X est la longitude et Y la latitude. Si le texte traverse la discontinuité de longitude, utilisez un SCR cartographique centré près du point de placement.
