import sys
import urllib.request

def download_file(url, output="data.txt"):
    """
    指定されたURLからデータをダウンロードし、出力ファイル（デフォルト: data.txt）に保存する関数です。
    URLのリソースにアクセスしてバイナリデータを取得し、ファイルにそのまま書き込みます。
    例外発生時にはエラーメッセージを出力します。
    """
    try:
        # URLを開いてレスポンスオブジェクトを取得
        response = urllib.request.urlopen(url)
        # レスポンスからバイナリデータを読み取る
        content = response.read()
        # 出力先ファイルをバイナリ書き込みモードで開き、取得したコンテンツを書き込む
        with open(output, "wb") as f:
            f.write(content)
        print(f"Downloaded content written to {output}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # コマンドライン引数が指定されていない場合は、使用方法を表示して終了する
    if len(sys.argv) < 2:
        print("Usage: python download.py <URL>")
        sys.exit(1)
    # コマンドライン引数で指定されたURLからファイルをダウンロードする
    download_file(sys.argv[1])