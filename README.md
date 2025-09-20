# Comet Data Processing Tools

彗星データをダウンロードし、STARBOOKTEN向けのCSVファイルに変換するためのPythonツール群です。

![STARBOOKTEN](images/starbookten.jpg)
*STARBOOKTEN - 自動導入赤道儀*

## 概要

このプロジェクトは、彗星データの取得から整形、データベース処理、アップロードまでの一連の処理を自動化するツールです。固定幅データやCSVデータの処理、SQLクエリの実行など、多様なデータ処理機能を提供します。

## ファイル構成

```
comet3/
├── download.py         # データダウンロード
├── fix2format.py       # フォーマット解析・生成
├── fix2csv.py          # 固定幅データをCSV変換
├── sql.py              # SQLクエリ実行
├── add_sbcomet.py      # データ追記・連番付与
├── upload.py           # ファイルアップロード
├── run_all.bat         # 全処理一括実行
├── 仕様書.txt          # 詳細仕様
└── README.md           # このファイル
```

## 必要な環境

- Python 3.7+
- requests ライブラリ (`pip install requests`)

## ツール詳細

### 1. download.py
指定されたURLからファイルをダウンロードし、`data.txt`として保存します。

```bash
python download.py <URL>
```

### 2. fix2format.py
入力ファイルの形式を自動判定し、フォーマット情報を生成します。

- **カンマ区切り**: 1行目からカラム名を抽出
- **スペース区切り**: 全行から各カラムの幅を算出

```bash
python fix2format.py [入力ファイル]
# デフォルト: python fix2format.py data.txt
```

**出力**: `inputformat.csv` (1列目: カラム名, 2列目: 幅情報)

### 3. fix2csv.py
`inputformat.csv`のフォーマット情報に基づき、固定幅データをCSVに変換します。

```bash
python fix2csv.py [入力ファイル] [出力ファイル]
# デフォルト: python fix2csv.py data.txt output.csv
```

### 4. sql.py
CSVファイルをSQLiteにロードし、SQLクエリを実行します。

```bash
# SQLファイルを使用
python sql.py query.sql

# 直接クエリを指定
python sql.py "SELECT * FROM tablename WHERE condition"

# ヘッダー付きで結果出力
python sql.py --h "SELECT * FROM cometEls WHERE column13 like 'C/2024 G3%'"
```

### 5. add_sbcomet.py
既存CSVファイルに新しいデータを連番付きで追記します。

```bash
python add_sbcomet.py [追記先ファイル] [追記元ファイル]
# デフォルト: python add_sbcomet.py sbcomet.txt sbcomet.csv
```

**特徴**:
- 既存データの最大連番を自動検出
- ファイルが存在しない場合は「STARBOOKCOMETFILE」ヘッダーを自動作成

### 6. upload.py
指定されたファイルをHTTP POSTでアップロードします。

```bash
python upload.py [ファイル] [IPアドレス]
# デフォルト: python upload.py sbcomet.txt 192.168.1.54
```

**エラーハンドリング**:
- タイムアウト設定 (10秒)
- 接続エラーの詳細表示
- ファイル存在確認

## 一括実行

全ての処理を順次実行するには:

```bash
run_all.bat
```

このバッチファイルは以下の処理を自動実行します:
1. データのダウンロード
2. フォーマット解析
3. CSV変換
4. データ追記
5. ファイルアップロード

## 使用例

### 基本的なワークフロー

```bash
# 1. 彗星データをダウンロード
python download.py https://example.com/comet_data.txt

# 2. データ形式を解析
python fix2format.py data.txt

# 3. CSVに変換
python fix2csv.py data.txt cometEls.csv

# 4. 既存データに追記
python add_sbcomet.py sbcomet.txt cometEls.csv

# 5. サーバーにアップロード
python upload.py sbcomet.txt 192.168.1.37
```

### SQLクエリの例

```bash
# 特定の彗星を検索
python sql.py --h "SELECT * FROM cometEls WHERE column13 LIKE 'C/2024%'"

# 彗星名から名称部分を抽出
python sql.py --h "SELECT TRIM(SUBSTR(column13, 1, INSTR(column13, '(')-1)) AS prefix, TRIM(SUBSTR(column13, INSTR(column13, '(')+1, INSTR(column13, ')') - INSTR(column13, '(')-1)) AS name FROM cometEls WHERE column13 LIKE '%(%)'"
```

## エラー対処

### よくある問題

1. **文字エンコーディングエラー**
   - ファイルがShift_JISでない場合、UTF-8での読み込みを自動で試行します

2. **ネットワークエラー**
   - `upload.py`はタイムアウトと接続エラーを適切にハンドリングします

3. **ファイル未存在エラー**
   - 各スクリプトでファイルの存在確認を行い、明確なエラーメッセージを表示します

## 開発・デバッグ

デバッグ情報を確認する場合は、各スクリプトがデバッグ出力を含んでいます:

- `add_sbcomet.py`: レコード処理の詳細
- `fix2format.py`: バッファ内容とカラム幅の計算過程
- `upload.py`: アップロード処理の状況

## ライセンス

このプロジェクトは内部使用目的で作成されています。

## 更新履歴

- v1.0: 初期バージョン
- v1.1: エラーハンドリングとデバッグ機能の強化
- v1.2: 一括処理バッチファイルの追加