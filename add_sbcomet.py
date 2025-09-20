import sys
import csv
import os

def read_max_value(dest_file):
    """
    指定された追記先CSVファイルから、既存データの第一列に記載されている数値を読み取り、
    その中から最大値を求める関数です。
    
    既存ファイルには先頭行にヘッダーがあるため、最初の1行はスキップします。
    数値が存在しない場合は、0を返します。
    """
    max_val = 0
    if os.path.exists(dest_file):
        with open(dest_file, "r", encoding="shift_jis") as f:
            reader = csv.reader(f)
            # ヘッダー行はスキップする
            header = next(reader, None)
            for row in reader:
                # 第一列が数字として認識できる場合、数値に変換し最大値かどうかチェックする
                if row and row[0].strip().isdigit():
                    num = int(row[0].strip())
                    if num > max_val:
                        max_val = num
    return max_val

def append_records(dest_file, src_file):
    """
    指定された追記元CSVファイルのデータを読み込み、
    追記先CSVファイルに連番付きで追記する関数です。
    
    処理概要:
    1. 追記先の既存ファイルから第一列の最大の数値を取得する（read_max_value関数）。
    2. 追記元ファイルの各レコードに対して、既存の最大値+1から始まる連番を第一列として付与する。
    3. 連番付きの新規レコードを追記先ファイルにappendモードで書き込む。
    
    各ファイルはShift_JISエンコーディングを使用しています。
    """
    # 追記元ファイルの存在確認
    if not os.path.exists(src_file):
        print(f"Error: Source file '{src_file}' not found.")
        return
    
    # 既存のCSVファイル(dest_file)から最大の数値を取得する
    current_max = read_max_value(dest_file)
    print(f"Debug: Current max value in {dest_file}: {current_max}")
    new_records = []
    
    # 追記するCSVファイル(src_file)のレコードを読み込む
    try:
        with open(src_file, "r", encoding="shift_jis") as f:
            reader = csv.reader(f)
            for row_num, row in enumerate(reader, 1):
                if not row:  # 空行をスキップ
                    continue
                # 新しい連番を生成（最大値に+1を順次加算）
                current_max += 1
                # 第一列に連番を付与し、元のレコードの2列目以降の内容をそのまま使用する
                new_row = [str(current_max)] + row[1:]
                new_records.append(new_row)
                print(f"Debug: Row {row_num}: {row} -> {new_row}")
    except UnicodeDecodeError:
        # Shift_JISで読めない場合はUTF-8で試行
        print(f"Debug: Trying UTF-8 encoding for {src_file}")
        with open(src_file, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row_num, row in enumerate(reader, 1):
                if not row:  # 空行をスキップ
                    continue
                current_max += 1
                new_row = [str(current_max)] + row[1:]
                new_records.append(new_row)
                print(f"Debug: Row {row_num}: {row} -> {new_row}")
    
    print(f"Debug: Total records to append: {len(new_records)}")
    
    # 既存ファイルに連番付きデータを追記する
    with open(dest_file, "a", newline="", encoding="shift_jis") as f:
        writer = csv.writer(f)
        for row in new_records:
            writer.writerow(row)
    
    print(f"{len(new_records)} records appended to {dest_file}")

if __name__ == "__main__":
    # コマンドライン引数が指定されなかった場合、既定値として "sbcomet.txt"（追記先）と "sbcomet.csv"（追記元）を使用する
    dest_file = sys.argv[1] if len(sys.argv) > 1 else "sbcomet.txt"
    src_file = sys.argv[2] if len(sys.argv) > 2 else "sbcomet.csv"
    
    # 追記先のファイルが存在しない場合は、ヘッダー行として["STARBOOKCOMETFILE"]を書き込み、連番追記の開始準備をする
    if not os.path.exists(dest_file):
        with open(dest_file, "w", newline="", encoding="shift_jis") as f:
            writer = csv.writer(f)
            writer.writerow(["STARBOOKCOMETFILE"])
        print(f"Header written to new file {dest_file}")
    
    # 追記処理を実行する
    append_records(dest_file, src_file)