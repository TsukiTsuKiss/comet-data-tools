import csv
import sqlite3
import argparse
import sys
import re
import os

def load_csv_to_db(csv_file, db_conn, table_name):
    """
    CSVファイルを読み込み、データベースにテーブルを作成してデータを挿入する関数。
    """
    with open(csv_file, 'r', encoding='shift_jis') as f:
        reader = csv.reader(f)
        headers = next(reader)
        columns = ', '.join([f'"{header}"' for header in headers])
        placeholders = ', '.join('?' * len(headers))
        insert_sql = f'INSERT INTO {table_name} ({columns}) VALUES ({placeholders})'
        
        db_conn.execute(f'CREATE TABLE IF NOT EXISTS {table_name} ({columns})')
        for row in reader:
            db_conn.execute(insert_sql, row)
        db_conn.commit()

def execute_query(db_conn, query, include_header):
    """
    指定されたSQLクエリを実行し、結果を出力する関数。
    """
    cursor = db_conn.execute(query)
    if include_header and cursor.description:
        headers = [description[0] for description in cursor.description]
        print(','.join(headers))
    for row in cursor:
        print(','.join(map(str, row)))

def main():
    """
    コマンドライン引数からSQLファイル(.sql)または
    SQLクエリを受け取り、指定されたテーブルのCSVファイルからデータを読み込みSQLを実行する。
    """
    parser = argparse.ArgumentParser(description='CSV to DB loader and SQL executor')
    parser.add_argument('sql_input', help='SQLファイル (.sql) または SQLクエリ を指定してください')
    parser.add_argument('--h', action='store_true', help='結果にヘッダーを含める')
    args = parser.parse_args()

    sql_arg = args.sql_input.strip()
    # 引数が既存の .sql ファイルの場合
    if sql_arg.lower().endswith(".sql") and os.path.isfile(sql_arg):
        try:
            with open(sql_arg, "r", encoding="utf8") as f:
                sql_query = f.read().strip()
        except Exception as e:
            print(f"Error reading SQL file: {e}")
            sys.exit(1)
    else:
        # .sqlファイルでない場合はSQLクエリとして扱う
        # （コマンドラインシェルがクオートを除去するため、チェックはファイル存在で判定）
        if sql_arg == "":
            print('Usage: python sql.py <SQLファイル (.sql)> または <"SQLクエリ">')
            sys.exit(1)
        sql_query = sql_arg

    # SQL文からテーブル名を抽出
    match = re.search(r'FROM\s+(\w+)', sql_query, re.IGNORECASE)
    if not match:
        print("Error: SQLクエリからテーブル名が抽出できませんでした。")
        sys.exit(1)
    
    table_name = match.group(1)
    csv_file = f'{table_name}.csv'

    db_conn = sqlite3.connect(':memory:')
    try:
        load_csv_to_db(csv_file, db_conn, table_name)
        execute_query(db_conn, sql_query, args.h)
    finally:
        db_conn.close()

if __name__ == '__main__':
    main()