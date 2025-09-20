import sys
import requests
import os

"""
仕様:
　・アップロードするファイル：指定がない場合は "sbcomet.txt"（デフォルト）
　・アップロード先IPアドレス：必須
　・出力：アップロード成功または失敗のメッセージを表示する
"""

# コマンドライン引数の処理
# 例1：python upload.py sbcomet.txt 192.168.1.54
# 例2：python upload.py 192.168.1.54（ファイルは省略時にデフォルト: sbcomet.txt を使用）
if len(sys.argv) == 2:
    # ファイル名が省略された場合、デフォルトファイル "sbcomet.txt" とIPアドレスを設定
    upload_file = "sbcomet.txt"
    ip_address = sys.argv[1]
elif len(sys.argv) >= 3:
    upload_file = sys.argv[1]
    ip_address = sys.argv[2]
else:
    print("Usage: python upload.py [アップロードするファイル] アップロード先IPアドレス")
    sys.exit(1)

# アップロード先のURLは、IPアドレスに基づいて作成します。
# ※アップロード先のエンドポイントは cometfile.html 内の情報に合わせ、ここでは "postcometfile.html" としています。
url = f'http://{ip_address}/postcometfile.html'

# ファイルの存在確認
if not os.path.exists(upload_file):
    print(f"アップロード失敗: ファイル '{upload_file}' が見つかりません")
    sys.exit(1)

# 指定されたファイルをバイナリモードで読み込み、アップロード処理を行う
try:
    with open(upload_file, 'rb') as f:
        files = {'filename': f}
        response = requests.post(url, files=files, timeout=10)
    
    if response.status_code == 200:
        print("アップロード成功")
    else:
        print(f"アップロード失敗: HTTPステータスコード {response.status_code}")
        
except requests.exceptions.ConnectTimeout:
    print(f"アップロード失敗: {ip_address} への接続がタイムアウトしました")
except requests.exceptions.ConnectionError:
    print(f"アップロード失敗: {ip_address} への接続ができませんでした")
except FileNotFoundError:
    print(f"アップロード失敗: ファイル '{upload_file}' が見つかりません")
except Exception as e:
    print(f"アップロード失敗: {e}")