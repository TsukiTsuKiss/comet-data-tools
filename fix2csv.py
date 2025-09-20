import sys
import csv

def convert_data_to_csv(data_file, format_file="inputformat.csv", output_csv="output.csv"):
    """
    指定された固定幅データファイル（data_file）を、フォーマット情報ファイル（format_file）に基づいてCSVに変換し、
    output_csvに書き出す関数です。
    
    1. format_file（デフォルト: inputformat.csv）を読み込み、各行の最初の要素をカラム名、2列目を各カラムの幅として取得します。
       ※フォーマット情報に不備がある場合はエラーメッセージを出力して処理を終了します。
    2. data_file（デフォルト: data.txt）を1行ずつ読み込み、各カラムの幅に従って文字列を切り出し、
       各フィールドから前後の不要な空白を削除（strip）してリストに格納します。
    3. 変換された各レコードをoutput_csv（デフォルト: output.csv）にCSV形式で書き込みます。
    4. 処理完了後、書き出し先のファイル名を標準出力に表示します。
    """
    try:
        # inputformat.csv の読み込み（各行： [カラム名, 幅情報]）
        with open(format_file, "r", encoding="utf8") as f:
            reader = csv.reader(f)
            format_rows = list(reader)
            if not format_rows:
                print("Format file is invalid.")
                return
            headers = [row[0] for row in format_rows]
            try:
                widths = [int(row[1]) for row in format_rows]
            except (IndexError, ValueError):
                print("Format file contains invalid width information.")
                return

        # データファイルの読み込みとCSV変換
        with open(data_file, "r", encoding="utf8") as f_in, \
             open(output_csv, "w", newline="", encoding="utf8") as f_out:
            writer = csv.writer(f_out)
            # ヘッダーの書き込み
            writer.writerow(headers)
            for line in f_in:
                # 改行文字を削除
                line = line.rstrip("\n")
                row = []
                start = 0
                # 各カラムの幅に基づいてフィールドを抽出
                for w in widths:
                    field = line[start:start+w].strip() if start < len(line) else ""
                    row.append(field)
                    start += w
                # 変換したレコードをCSVに書き込み
                writer.writerow(row)
        print(f"CSV written to {output_csv}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # コマンドライン引数が指定されていない場合は既定値 "data.txt" と "output.csv" を使用します
    data_file = sys.argv[1] if len(sys.argv) > 1 else "data.txt"
    output_csv = sys.argv[2] if len(sys.argv) > 2 else "output.csv"
    convert_data_to_csv(data_file, "inputformat.csv", output_csv)