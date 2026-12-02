import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv()

class DatabaseManager:
    def __init__(self):
        # os.getenvで環境変数から直接取得
        self.host = os.getenv('DB_HOST', 'localhost')
        self.port = int(os.getenv('DB_PORT', '3306'))
        self.user = os.getenv('DB_USER', 'root')
        self.password = os.getenv('DB_PASSWD', '')
        self.db = os.getenv('DB_NAME', 'team5')
        self.connection = None
        self.cursor = None
        print(self.host, self.user, self.password, self.db)

    # db接続
    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host = self.host,
                port = self.port,
                user = self.user,
                password = self.password,
                use_pure=True,
                db = self.db
            )
            self.cursor = self.connection.cursor(dictionary=True)
            print("データベースに接続しました。")
            return True
        except mysql.connector.Error as err:
            print(f"接続エラー:{err}")
            return False
        
    # db切断
    def disconnect(self):
        if self.cursor:
            self.cursor.close()
        if self.connection and self.connection.is_connected():
            self.connection.close()

    # データ取得(all)
    # params は tuple で渡す例: (user_id,) / (email, pass_hash)
    def fetch_all(self,sql,params=None):
        if self.cursor is None:
            return None
        try:
            if params is None:
                self.cursor.execute(sql)
            elif isinstance(params, (list, tuple)):
                self.cursor.execute(sql, params)
            else:
                self.cursor.execute(sql, (params,))
            return self.cursor.fetchall()
        except mysql.connector.Error as err:
            print(f"クエリエラー:{err}")
            return None

    # データ取得(one)
    def fetch_one(self,sql,params=None):
        if self.cursor is None:
            return None
        try:
            if params is None:
                self.cursor.execute(sql)
            elif isinstance(params, (list, tuple)):
                self.cursor.execute(sql, params)
            else:
                self.cursor.execute(sql, (params,))
            return self.cursor.fetchone()
        except mysql.connector.Error as err:
            print(f"クエリエラー:{err}")
            return None
        
    # データ操作（INSERT/UPDATE/DELETE）
    # params は tuple で渡す例: (email, pass_hash, f_name)
    # 成功時は lastrowid を返す（INSERT の場合に使用可）
    def execute_query(self, sql, params=None):
        if self.cursor is None:
            return None
        try:
            if params is None:
                self.cursor.execute(sql)
            elif isinstance(params, (list, tuple)):
                self.cursor.execute(sql, params)
            else:
                self.cursor.execute(sql, (params,))
            self.connection.commit()
            return self.cursor.lastrowid if self.cursor.lastrowid else True
        except mysql.connector.Error as err:
            print(f"クエリエラー:{err}")
            self.last_error = str(err)
            self.connection.rollback()
            return False


