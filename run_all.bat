@echo off
echo 彗星データをダウンロードして、STARBOOKTEN向けのCSVファイルに変換します。
python download.py https://www.minorplanetcenter.net/iau/MPCORB/CometEls.txt
python fix2format.py data.txt
python fix2csv.py data.txt cometEls.csv
python sql.py sbcomet.sql > sbcomet.csv
python add_sbcomet.py
REM IPアドレスは適宜変更してください
REM 空データをアップロードして古いデータを削除します
python upload.py sbcomet_delete.txt 192.168.1.19
REM 実データをアップロードします
python upload.py 192.168.1.19
