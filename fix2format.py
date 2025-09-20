import sys
import csv

def generate_format(input_file, output_file="inputformat.csv"):
    """
    入力ファイルの内容に基づき、フォーマット情報を生成する関数です。
    
    1. 入力ファイルを読み込みます。ファイルが空の場合はエラーメッセージを出力して終了します。
    2. 1行目にカンマが含まれている場合、カンマ区切りと判断し、1行目の各項目をカラム名として抽出します。
       ※各カラムの幅は、カラム名の文字数をそのまま幅として使用します。
    3. 1行目にカンマが含まれていない場合、スペース区切りと判断します。
       ※全行から各位置の文字情報を統合し、空白となっている箇所から区切り位置を特定し、
         各列の幅を計算します。カラム名は "Column1", "Column2", ... と命名されます。
    4. 生成されたフォーマット情報（カラム名, カラム幅）を output_file（デフォルト: inputformat.csv）に出力します。
    """
    try:
        # 入力ファイルを読み込み、各行をリストとして取得
        with open(input_file, "r", encoding="utf8") as f:
            lines = f.readlines()
        if not lines:
            print("Input file is empty.")
            return

        # カンマ区切りの場合の処理
        if "," in lines[0]:
            first_line = lines[0].strip()
            # カンマで区切られた各項目をカラム名として抽出する
            columns = [col.strip() for col in first_line.split(",")]
            # 各カラムの幅は、カラム名の文字数を使用（簡易的な実装）
            widths = [len(col) for col in columns]
        else:
            # スペース区切りの場合の処理
            # 全行から文字数の最大値（行の長さ）を取得
            max_length = max(len(line.rstrip("\n")) for line in lines)
            # max_length分の空白からなるバッファを作成
            buffer = list(" " * max_length)
            # 各行の内容をバッファに反映（スペース以外の文字で上書き）することで、各位置の情報を統合
            for line in lines:
                line = line.rstrip("\n")
                for i, ch in enumerate(line):
                    if ch != " ":
                        buffer[i] = ch
            # デバッグ用: バッファの内容を確認
            print(f"Debug: Buffer content: {''.join(buffer)}")
            print(f"Debug: Buffer length: {len(buffer)}")
            # バッファ中の連続した空白部分の終了位置を区切り位置として特定する
            delim_positions = []
            i = 0
            while i < max_length:
                if buffer[i] == " ":
                    while i < max_length and buffer[i] == " ":
                        i += 1
                    delim_positions.append(i - 1)
                else:
                    i += 1
            # 区切り位置に基づいて各列の幅とカラム数を決定する
            columns = []
            widths = []
            start = 0
            for d in delim_positions:
                col_width = d - start + 1
                widths.append(col_width)
                columns.append(f"Column{len(columns)+1}")
                start = d + 1
            # 最後の列があれば、その幅を計算して追加する
            if start < max_length:
                col_width = max_length - start
                widths.append(col_width)
                columns.append(f"Column{len(columns)+1}")

        # 出力: 各行にカラム名（1列目）と幅情報（2列目）をCSV形式で書き出す
        with open(output_file, "w", newline="", encoding="utf8") as f:
            writer = csv.writer(f)
            for name, width in zip(columns, widths):
                writer.writerow([name, width])
        print(f"Format written to {output_file}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else "data.txt"
    generate_format(input_file)