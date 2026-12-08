from qgis.PyQt.QtCore import QLocale
from qgis.core import QgsSettings


JAPANESE = {
    "Text to Polygon": "文字をポリゴン化",
    "Place text as polygons": "文字をポリゴンとして配置",
    "Text": "文字",
    "Font": "フォント",
    "Font family": "フォント名",
    "Bold": "太字",
    "Italic": "斜体",
    "Style": "書式",
    "Text height": "文字の高さ",
    "Height unit": "高さの単位",
    "Rotation": "回転",
    "Rotation (degrees)": "回転角（度）",
    "Tilt": "傾き",
    "Tilt (degrees)": "傾き（度）",
    "Anchor": "基準位置",
    "Top left": "左上",
    "Top center": "上中央",
    "Top right": "右上",
    "Middle left": "左中央",
    "Center": "中央",
    "Middle right": "右中央",
    "Bottom left": "左下",
    "Bottom center": "下中央",
    "Bottom right": "右下",
    "Counterclockwise from local east.": "起点の真東を基準に反時計回りが正です。",
    "Horizontal tilt before rotation. Positive angles lean right.": "回転前に文字を左右に傾けます。正の角度で右に傾きます。",
    "Which part of the text to align with the picked coordinate.": "指定した座標に合わせる文字の位置です。",
    "Coordinate CRS": "入力座標の座標参照系",
    "X / longitude": "X / 経度",
    "Y / latitude": "Y / 緯度",
    "Pick on map": "地図で位置を指定",
    "Placement point": "配置位置",
    "Add polygon": "ポリゴンを追加",
    "Add text polygon": "文字ポリゴンを追加",
    "Text polygons": "文字ポリゴン",
    "Enter text and pick an anchor, or enter X and Y.": "文字を入力し、地図で位置を指定するか、X・Y 座標を入力してください。",
    "Enter numeric X and Y coordinates.": "X・Y 座標を数値で入力してください。",
    "Enter finite coordinates and select a valid coordinate CRS.": "有限の座標値を入力し、有効な座標参照系を選択してください。",
    "Preview ready. Add the polygon to the layer.": "プレビューを確認し、ポリゴンをレイヤーに追加してください。",
    "Polygon added. Export the temporary layer to save it.": "ポリゴンを追加しました。保存するには一時レイヤーをエクスポートしてください。",
    "Could not create the text layer fields.": "文字レイヤーの属性フィールドを作成できませんでした。",
    "Could not add the text polygon.": "文字ポリゴンを追加できませんでした。",
    "The text has no drawable font outlines.": "入力した文字に描画できる輪郭がありません。",
    "Could not construct a valid font outline.": "有効な文字の輪郭を作成できませんでした。",
    "Text height must be positive.": "文字の高さは 0 より大きい値にしてください。",
    "Enter a finite rotation and a tilt between −60° and 60°.": "回転には有限の値を、傾きには −60° から 60° の値を入力してください。",
    "Select a valid coordinate system.": "有効な座標参照系を選択してください。",
    "Enter longitude between −180 and 180 and latitude between −90 and 90.": "経度は −180° から 180°、緯度は −90° から 90° の範囲で入力してください。",
    "The origin is outside the coordinate system.": "指定位置が座標参照系の範囲外です。",
    "Could not create a local meter-based coordinate system.": "メートル単位の局所座標参照系を作成できませんでした。",
    "The text crosses the longitude seam. Use a projected CRS centered near the origin.": "文字が経度の境界をまたぎます。配置位置の近くを中心とする投影座標参照系を使用してください。",
    "The text does not form a valid polygon in the map CRS at this location.": "この位置では、地図の座標参照系で有効なポリゴンを作成できません。",
    (
        "Convert text into a polygon feature at a point. Pick the point on the "
        "map or enter coordinates with a CRS. Height is measured before rotation. "
        "Positive rotation is counterclockwise from local east. Positive tilt "
        "leans the text to the right before rotation."
    ): (
        "指定位置に文字の形をしたポリゴン地物を作成します。地図をクリックするか、"
        "座標参照系と座標を入力してください。高さは回転前の値です。"
        "回転は起点の真東から反時計回りが正で、正の傾きは回転前の文字を右に傾けます。"
    ),
}


def tr(message):
    settings = QgsSettings()
    if settings.value("locale/overrideFlag", False, bool):
        locale = settings.value("locale/userLocale", "", str)
    else:
        locale = QLocale.system().name()
    language = locale.replace("-", "_").split("_", 1)[0].lower()
    return JAPANESE.get(message, message) if language == "ja" else message
