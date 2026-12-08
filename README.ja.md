# Text to Polygon for QGIS

[English](README.md) · **日本語** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md)

## 概要

文字の輪郭を、QGISで編集できるポリゴンに変換します。
![QGISで地図上に挨拶の文字を配置した例](demo.jpg)

背景地図 · [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)


## 主な機能

- 地図をクリックするか、座標を入力して文字を配置できます。
- フォント、高さと単位、基準位置、回転、傾きを指定できます。
- 配置をプレビューでき、プロセシングツールボックスからも実行できます。

UIはQGISの表示言語に従います。日本語、米国英語、スペイン語、フランス語、ドイツ語に対応しています。

## インストール

QGIS 3.44以降が必要です。

1. [v1.0.0のZIPをダウンロード](https://github.com/tsujl/qgis-text-to-polygon/releases/download/v1.0.0/text-to-polygon-v1.0.0.zip)します。
2. **プラグイン → プラグインの管理とインストール → ZIPからインストール** でZIPを指定します。
3. ツールバーのアイコンを押して開きます。結果を残すには、一時レイヤーをGeoPackageなどに書き出します。
