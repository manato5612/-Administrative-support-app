# ==========================================================
# Filename      : run.py
# Descriptions  : Flaskアプリケーションの起動スクリプト
#                起動時に libsass + watchdog で SCSS を自動コンパイル
#                起動時に .venv の作成確認と依存関係の同期を自動実行
# ==========================================================
import os
import subprocess
import sys
import glob

# 自動セットアップ: .venv を準備し、依存を同期して venv 内の Python で再実行
_PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
_VENV_DIR = os.path.join(_PROJECT_ROOT, '.venv')
_REQUIREMENTS = os.path.join(_PROJECT_ROOT, 'requirements.txt')


def _ensure_venv():
    """仮想環境を準備し、依存を同期して venv 内の Python で再実行"""
    in_venv = sys.prefix != sys.base_prefix
    _bin_dir = 'Scripts' if sys.platform == 'win32' else 'bin'
    _py = os.path.join(
        _VENV_DIR,
        _bin_dir,
        'python.exe' if sys.platform == 'win32' else 'python',
    )
    if not os.path.exists(_py):
        print('[setup] Creating virtual environment...')
        cmd = [sys.executable, '-m', 'venv']
        if os.path.exists(_VENV_DIR):
            cmd.append('--clear')
        cmd.append(_VENV_DIR)
        subprocess.run(cmd, check=True)

    print('[setup] Syncing dependencies...')
    # Windows では pip.exe のパス解決に失敗しやすいため、常に "python -m pip" を使う
    subprocess.run([_py, '-m', 'pip', 'install', '-r', _REQUIREMENTS], check=True)

    if (not in_venv) or (
        os.path.normcase(os.path.abspath(sys.executable))
        != os.path.normcase(os.path.abspath(_py))
    ):
        if sys.platform == 'win32':
            sys.exit(subprocess.call([_py] + sys.argv))
        os.execv(_py, [_py] + sys.argv)


_ensure_venv()

# ==========================================================
# 以下、アプリケーション本体
# ==========================================================
import atexit

import sass
from watchdog.observers.polling import PollingObserver
from watchdog.events import FileSystemEventHandler
from app import create_app
from dotenv import load_dotenv
load_dotenv()
# create_appファクトリ関数を呼び出してアプリケーションインスタンスを作成


# パス設定
PROJECT_ROOT = _PROJECT_ROOT
SCSS_DIR = os.path.join(PROJECT_ROOT, 'app', 'static', 'CSS', 'scss')
COMMON_SCSS_ENTRY = os.path.join(SCSS_DIR, 'common.scss')
COMPILED_DIR = os.path.join(PROJECT_ROOT, 'app', 'static', 'CSS', 'compiled')
COMMON_CSS_OUTPUT = os.path.join(COMPILED_DIR, 'common.css')
LEGACY_MAIN_CSS_OUTPUT = os.path.join(COMPILED_DIR, 'main.css')
PAGE_SCSS_GLOB = os.path.join(SCSS_DIR, 'pages', '_*.scss')
PAGES_CSS_OUTPUT_DIR = os.path.join(COMPILED_DIR, 'pages')

# watchdog オブザーバー
_observer = None


def _compile_scss():
    """共通SCSS + ページSCSSをCSSにコンパイル"""
    try:
        common_css = sass.compile(
            filename=COMMON_SCSS_ENTRY,
            include_paths=[SCSS_DIR],
            output_style='expanded',
        )
        os.makedirs(COMPILED_DIR, exist_ok=True)
        with open(COMMON_CSS_OUTPUT, 'w', encoding='utf-8') as f:
            f.write(common_css)

        # 既存参照との互換のため main.css にも同内容を書き出す
        with open(LEGACY_MAIN_CSS_OUTPUT, 'w', encoding='utf-8') as f:
            f.write(common_css)

        os.makedirs(PAGES_CSS_OUTPUT_DIR, exist_ok=True)
        page_entries = sorted(glob.glob(PAGE_SCSS_GLOB))
        for page_entry in page_entries:
            page_css = sass.compile(
                filename=page_entry,
                include_paths=[SCSS_DIR],
                output_style='expanded',
            )
            page_name = os.path.basename(page_entry)
            # _new-account.scss -> new-account.css
            page_name = page_name[1:-5]
            page_output = os.path.join(PAGES_CSS_OUTPUT_DIR, f'{page_name}.css')
            with open(page_output, 'w', encoding='utf-8') as f:
                f.write(page_css)

        print(f'[sass] Compiled common + {len(page_entries)} page styles successfully.')
    except sass.CompileError as e:
        print(f'[sass] Compile error: {e}')


class ScssEventHandler(FileSystemEventHandler):
    """SCSS ファイルの変更を検知してコンパイル"""

    def on_modified(self, event):
        if event.is_directory:
            return
        if event.src_path.endswith(('.scss', '.sass')):
            _compile_scss()


def _start_sass_watch():
    """SCSS の監視を開始"""
    global _observer

    if not os.path.exists(COMMON_SCSS_ENTRY):
        print(f'Warning: SCSS file not found: {COMMON_SCSS_ENTRY}')
        return

    # 初回コンパイル
    _compile_scss()

    # ファイル監視を開始（PollingObserver は環境に依存しにくい）
    event_handler = ScssEventHandler()
    _observer = PollingObserver()
    _observer.schedule(event_handler, SCSS_DIR, recursive=True)
    _observer.start()
    print('[sass] Watching SCSS files...')

def _stop_sass_watch():
    """SCSS 監視を停止"""
    global _observer
    if _observer:
        _observer.stop()
        _observer.join()
        print('[sass] Stopped.')

def _run_migrations():
    """仮想環境のFlaskコマンドを使ってDBを最新の状態に更新する"""
    print('[setup] Checking database migrations...')
    _bin_dir = 'Scripts' if sys.platform == 'win32' else 'bin'
    _py = os.path.join(_VENV_DIR, _bin_dir, 'python.exe' if sys.platform == 'win32' else 'python')
    
    try:
        # 'flask db upgrade' を実行（設計図をDBに反映）
        subprocess.run([_py, '-m', 'flask', 'db', 'upgrade'], check=True)
        print('[setup] Database migrations applied successfully.')
    except subprocess.CalledProcessError:
        print('[setup] Migration failed. Make sure "migrations" folder exists.')

def create_database_if_not_exists():
    import pymysql  
    db_name = "team5"
    
    db_host = os.getenv('DB_HOST', 'localhost')
    db_user = os.getenv('DB_USER', 'root')
    db_pass = os.getenv('DB_PASSWD', '')
    db_port = int(os.getenv('DB_PORT', '3306'))

    try:
        # DB名を指定せずに接続（サーバー自体に繋ぐ）
        conn = pymysql.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            port=db_port,
            charset='utf8mb4'
        )
        with conn.cursor() as cursor:
            # データベース作成
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name} CHARACTER SET utf8mb4;")
        conn.commit()
        conn.close()
        print(f"[setup] Database '{db_name}' check/creation completed.")
    except Exception as e:
        print(f"[setup] critical: Database automation failed.")
        print(f"Error details: {e}")

if __name__ == '__main__':
    _start_sass_watch()
    atexit.register(_stop_sass_watch)
    create_database_if_not_exists()
    app = create_app()
    _run_migrations()
    try:
        from app import seed
        print("seedが呼び出されている")
        seed.seed_data(app)
        print('[setup] Seed data check completed.')
    except ImportError:
        print('[setup] seed.py not found. Skipping data seeding.')
    except Exception as e:
        print(f'[setup] Seed error: {e}')
    port = int(os.getenv('PORT', '5000'))
    debug_mode = os.getenv('FLASK_DEBUG', 'false').lower() == 'true'
    app.run(debug=debug_mode, host='127.0.0.1', port=port)
