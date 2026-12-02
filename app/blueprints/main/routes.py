import io
import json
import os
import hashlib
from datetime import date, datetime

from flask import jsonify, redirect, render_template, request, send_file, session, url_for

from app.blueprints.main import bp
from app.db_set import DatabaseManager
from app.pdf_utils import fill_moving_pdf

# 転出届PDFテンプレートパス
_PDF_TEMPLATE = os.path.join(
    os.path.dirname(__file__), '..', '..', 'static', 'pdf', 'yuusoutennsyutu.pdf'
)

# 生成済みPDF保存先ディレクトリ（static配下には置かず認可付きルート経由で配信）
_PDF_GENERATED_DIR = os.path.join(
    os.path.dirname(__file__), '..', '..', '..', 'instance', 'generated_pdfs'
)

# flow_key → procedure_id のマッピング
# questions テーブルの procedure_id=1 は転出届（引越し）の設問
FLOW_PROCEDURE_MAP = {
    'pregnancy-birth':       None,  # 質問未作成
    'childcare':             4,
    'education':             5,
    'marriage-divorce':      6,
    'moving':                1,     # 転出届設問 (procedure_id=1)
    'employment-retirement': 11,
    'elderly-care':          None,
    'bereavement':           14,
    'certificates':          None,
    'consultation-troubles': None,
    'other':                 None,
}

FLOW_DISPLAY_NAME_MAP = {
    'moving': '引越し',
    'childcare': '子育て',
    'education': '教育',
    'marriage-divorce': '結婚・離婚',
    'employment-retirement': '就職・退職',
    'bereavement': 'ご不幸',
}

PROCEDURE_FLOW_MAP = {
    procedure_id: flow_key
    for flow_key, procedure_id in FLOW_PROCEDURE_MAP.items()
    if procedure_id
}


def _flow_key_from_procedure_id(procedure_id):
    return PROCEDURE_FLOW_MAP.get(procedure_id, '')


def _display_title_from_flow(flow_key, fallback_title='手続き'):
    return (FLOW_DISPLAY_NAME_MAP.get(flow_key) or fallback_title or '手続き').strip()


def _to_base36(num: int) -> str:
    chars = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    if num <= 0:
        return '0'
    out = []
    while num > 0:
        num, rem = divmod(num, 36)
        out.append(chars[rem])
    return ''.join(reversed(out))


def _build_roadmap_display_id(user_id=None, procedure_id=None, flow_key='', pdf_basename='', document_id=None):
    source = '|'.join([
        str(user_id or 'guest'),
        str(procedure_id or 'none'),
        str(flow_key or 'none'),
        str(document_id or 'none'),
        str(pdf_basename or 'no-pdf'),
    ])
    # 英数字8桁（0-9, A-Z）
    digest = hashlib.sha256(source.encode('utf-8')).digest()
    n = int.from_bytes(digest[:8], 'big') % (36 ** 8)
    return _to_base36(n).rjust(8, '0')


@bp.route('/')
@bp.route('/opening')
def opening():
    return render_template('main/opening.html')


@bp.route('/procedure-management')
def procedure_management():
    user_id = session.get('user_id')
    roadmap_entries = []
    rows = []

    # 手続き管理はログイン前提（未ログインだと「生成したのに出ない」誤解が起きやすい）
    if not user_id:
        return redirect(url_for('auth.login'))

    db = DatabaseManager()
    if db.connect():
        try:
            rows = db.fetch_all(
                '''
                SELECT
                    d.id AS document_id,
                    d.procedure_id,
                    d.file_name,
                    d.created_at,
                    p.name AS procedure_name,
                    t.status
                FROM documents d
                LEFT JOIN procedures p
                  ON p.id = d.procedure_id
                LEFT JOIN tasks t
                  ON t.user_id = d.user_id
                 AND t.procedure_id = d.procedure_id
                WHERE d.user_id = %s
                ORDER BY d.created_at DESC, d.id DESC
                ''',
                (user_id,),
            ) or []
        finally:
            db.disconnect()

    for row in rows:
        procedure_id = row.get('procedure_id')
        flow_key = _flow_key_from_procedure_id(procedure_id)
        file_name = (row.get('file_name') or '').strip()
        display_id = _build_roadmap_display_id(
            user_id=user_id,
            procedure_id=procedure_id,
            flow_key=flow_key,
            pdf_basename=file_name,
            document_id=row.get('document_id'),
        )

        created_at = row.get('created_at')
        if isinstance(created_at, datetime):
            created_date = created_at.strftime('%Y/%m/%d')
        else:
            created_date = str(created_at or '').split(' ')[0].replace('-', '/')

        status = (row.get('status') or '').strip()
        progress_percent = 100 if status == 'completed' else 0
        title = _display_title_from_flow(flow_key, row.get('procedure_name') or '手続き')

        roadmap_entries.append({
            'title': title,
            'display_id': display_id,
            'created_date': created_date,
            'progress_percent': progress_percent,
            'procedure_id': procedure_id,
            'document_id': row.get('document_id'),
            'pdf_name': file_name,
            'url': url_for(
                'main.roadmap',
                flow_key=flow_key,
                doc_id=row.get('document_id'),
            ),
        })

    # documents に未登録でも generated PDF があるケースを拾う
    save_dir = os.path.abspath(_PDF_GENERATED_DIR)
    listed_file_names = {os.path.basename((row.get('file_name') or '').strip()) for row in rows}
    if os.path.isdir(save_dir):
        try:
            file_entries = sorted(
                [
                    f for f in os.listdir(save_dir)
                    if f.startswith(f'tensyutsu_{user_id}_') and f.endswith('.pdf')
                ],
                key=lambda f: os.path.getmtime(os.path.join(save_dir, f)),
                reverse=True,
            )
        except OSError:
            file_entries = []

        for file_name in file_entries:
            if file_name in listed_file_names:
                continue

            parts = file_name.replace('.pdf', '').split('_')
            procedure_id = None
            if len(parts) >= 4 and parts[0] == 'tensyutsu':
                try:
                    procedure_id = int(parts[2])
                except (TypeError, ValueError):
                    procedure_id = None

            flow_key = _flow_key_from_procedure_id(procedure_id)
            created_date = datetime.fromtimestamp(
                os.path.getmtime(os.path.join(save_dir, file_name))
            ).strftime('%Y/%m/%d')

            roadmap_entries.append({
                'title': _display_title_from_flow(flow_key, '手続き'),
                'display_id': _build_roadmap_display_id(
                    user_id=user_id,
                    procedure_id=procedure_id,
                    flow_key=flow_key,
                    pdf_basename=file_name,
                    document_id=None,
                ),
                'created_date': created_date,
                'progress_percent': 100,
                'procedure_id': procedure_id,
                'document_id': None,
                'pdf_name': file_name,
                'url': url_for(
                    'main.roadmap',
                    flow_key=flow_key,
                    pdf_name=file_name,
                ),
            })

    # tasks だけ存在（documents/PDF未生成）でも表示する
    # 例: PDFテンプレートが無い / PDF生成に失敗したが、手続き自体は完了しているケース
    existing_proc_ids = {e.get('procedure_id') for e in roadmap_entries if e.get('procedure_id')}
    db = DatabaseManager()
    if db.connect():
        try:
            task_rows = db.fetch_all(
                '''
                SELECT procedure_id, status, completed_at, last_interacted_at
                FROM tasks
                WHERE user_id = %s
                  AND status IN ('in_progress', 'completed')
                ORDER BY COALESCE(completed_at, last_interacted_at) DESC
                ''',
                (user_id,),
            ) or []
        finally:
            db.disconnect()
    else:
        task_rows = []

    for trow in task_rows:
        procedure_id = trow.get('procedure_id')
        if not procedure_id or procedure_id in existing_proc_ids:
            continue

        flow_key = _flow_key_from_procedure_id(procedure_id)
        title = _display_title_from_flow(flow_key, '手続き')
        status = (trow.get('status') or '').strip()
        progress_percent = 100 if status == 'completed' else 0

        dt = trow.get('completed_at') or trow.get('last_interacted_at')
        if isinstance(dt, datetime):
            created_date = dt.strftime('%Y/%m/%d')
        else:
            created_date = str(dt or '').split(' ')[0].replace('-', '/')

        roadmap_entries.append({
            'title': title,
            'display_id': _build_roadmap_display_id(
                user_id=user_id,
                procedure_id=procedure_id,
                flow_key=flow_key,
                pdf_basename='',
                document_id=None,
            ),
            'created_date': created_date,
            'progress_percent': progress_percent,
            'procedure_id': procedure_id,
            'document_id': None,
            'pdf_name': '',
            'url': url_for('main.roadmap', flow_key=flow_key),
        })

    return render_template(
        'main/procedure_management.html',
        title='手続き管理',
        roadmap_entries=roadmap_entries,
    )


@bp.route('/procedure-management/delete', methods=['POST'])
def delete_procedure_management_entry():
    """手続き管理の削除（documents または generated PDF）"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'ok': False, 'error': 'ログインが必要です。'}), 401

    data = request.get_json(force=True, silent=True) or {}
    doc_id = data.get('doc_id')
    pdf_name = (data.get('pdf_name') or '').strip()
    proc_id = data.get('proc_id')

    save_dir = os.path.abspath(_PDF_GENERATED_DIR)

    # documents から削除
    if doc_id:
        try:
            doc_id = int(doc_id)
        except (TypeError, ValueError):
            return jsonify({'ok': False, 'error': '不正なIDです。'}), 400

        db = DatabaseManager()
        if not db.connect():
            return jsonify({'ok': False, 'error': 'DB接続エラー。'}), 500

        try:
            doc = db.fetch_one(
                'SELECT id, file_path, file_name FROM documents WHERE id = %s AND user_id = %s',
                (doc_id, user_id),
            )
            if not doc:
                return jsonify({'ok': False, 'error': '対象が見つかりません。'}), 404

            ok = db.execute_query(
                'DELETE FROM documents WHERE id = %s AND user_id = %s',
                (doc_id, user_id),
            )
            if ok is False:
                return jsonify({'ok': False, 'error': '削除に失敗しました。'}), 500
        finally:
            db.disconnect()

        # 生成ファイルも可能なら削除
        file_path = (doc.get('file_path') or '').strip()
        file_name = (doc.get('file_name') or '').strip()
        candidate = os.path.basename(file_path) if file_path else os.path.basename(file_name)
        if candidate:
            pdf_path = os.path.join(save_dir, candidate)
            png_path = pdf_path.replace('.pdf', '.png')
            for p in [pdf_path, png_path]:
                try:
                    if os.path.exists(p):
                        os.remove(p)
                except OSError:
                    pass

        return jsonify({'ok': True})

    # generated PDF だけ削除（documents 未登録のケース）
    if pdf_name:
        candidate = os.path.basename(pdf_name)
        expected_prefix = f'tensyutsu_{user_id}_'
        if not (candidate.startswith(expected_prefix) and candidate.endswith('.pdf')):
            return jsonify({'ok': False, 'error': '不正なファイル名です。'}), 400

        pdf_path = os.path.join(save_dir, candidate)
        png_path = pdf_path.replace('.pdf', '.png')
        deleted_any = False
        for p in [pdf_path, png_path]:
            try:
                if os.path.exists(p):
                    os.remove(p)
                    deleted_any = True
            except OSError:
                pass

        if not deleted_any:
            return jsonify({'ok': False, 'error': '対象ファイルが見つかりません。'}), 404

        return jsonify({'ok': True})

    # tasks ベースで削除（documents / answers もFKで消える）
    if proc_id:
        try:
            proc_id = int(proc_id)
        except (TypeError, ValueError):
            return jsonify({'ok': False, 'error': '不正な手続きIDです。'}), 400

        db = DatabaseManager()
        if not db.connect():
            return jsonify({'ok': False, 'error': 'DB接続エラー。'}), 500
        try:
            ok = db.execute_query(
                'DELETE FROM tasks WHERE user_id = %s AND procedure_id = %s',
                (user_id, proc_id),
            )
            if ok is False:
                return jsonify({'ok': False, 'error': '削除に失敗しました。'}), 500
        finally:
            db.disconnect()

        # 生成ファイル（この手続きのもの）も可能なら削除
        try:
            prefix = f'tensyutsu_{user_id}_{proc_id}_'
            for f in os.listdir(save_dir):
                if not f.startswith(prefix):
                    continue
                if not (f.endswith('.pdf') or f.endswith('.png')):
                    continue
                try:
                    os.remove(os.path.join(save_dir, f))
                except OSError:
                    pass
        except OSError:
            pass

        return jsonify({'ok': True})

    return jsonify({'ok': False, 'error': '削除対象が指定されていません。'}), 400


@bp.route('/roadmap')
def roadmap():
    flow_key = request.args.get('flow_key', '')
    if flow_key not in FLOW_PROCEDURE_MAP:
        flow_key = 'moving'
    user_id = session.get('user_id')
    requested_doc_id = request.args.get('doc_id', type=int)
    requested_pdf_name = (request.args.get('pdf_name') or '').strip()
    procedure_id = FLOW_PROCEDURE_MAP.get(flow_key)
    pdf_url = None

    save_dir = os.path.abspath(_PDF_GENERATED_DIR)
    selected_document_id = None
    pdf_basename = None

    # ─── 0) doc_id 指定時: その書類を優先取得 ──
    if user_id and requested_doc_id:
        db = DatabaseManager()
        if db.connect():
            try:
                doc = db.fetch_one(
                    '''
                    SELECT id, procedure_id, file_name, file_path
                    FROM documents
                    WHERE id = %s AND user_id = %s
                    ''',
                    (requested_doc_id, user_id),
                )
            finally:
                db.disconnect()
        else:
            doc = None

        if doc:
            selected_document_id = doc.get('id')
            procedure_id = doc.get('procedure_id') or procedure_id
            if not flow_key:
                flow_key = _flow_key_from_procedure_id(procedure_id)

            file_path = (doc.get('file_path') or '').strip()
            file_name = (doc.get('file_name') or '').strip()
            file_basename = os.path.basename(file_path) if file_path else file_name

            if file_basename:
                candidate_path = os.path.join(save_dir, file_basename)
                if os.path.exists(candidate_path):
                    pdf_basename = file_basename

    # ─── 0.5) pdf_name 指定時: その生成ファイルを優先取得 ──
    if not pdf_basename and user_id and requested_pdf_name:
        candidate = os.path.basename(requested_pdf_name)
        expected_prefix = f'tensyutsu_{user_id}_'
        candidate_path = os.path.join(save_dir, candidate)
        if candidate.startswith(expected_prefix) and os.path.exists(candidate_path):
            pdf_basename = candidate
            parts = candidate.replace('.pdf', '').split('_')
            if len(parts) >= 4:
                try:
                    procedure_id = int(parts[2])
                except (TypeError, ValueError):
                    pass
            if not flow_key:
                flow_key = _flow_key_from_procedure_id(procedure_id)

    # ─── ① user_id + procedure_id が分かっている場合 → 最新ファイルを取得 ──
    if not pdf_basename and user_id and procedure_id:
        try:
            prefix = f'tensyutsu_{user_id}_{procedure_id}_'
            matched = [
                f for f in os.listdir(save_dir)
                if f.startswith(prefix) and f.endswith('.pdf')
            ]
            if matched:
                pdf_basename = max(matched, key=lambda f: os.path.getmtime(os.path.join(save_dir, f)))
        except OSError:
            pass

    # ─── ② user_id だけある場合 → generated/ から最新ファイルを取得 ──
    if not pdf_basename and user_id:
        try:
            prefix = f'tensyutsu_{user_id}_'
            matched = [
                f for f in os.listdir(save_dir)
                if f.startswith(prefix) and f.endswith('.pdf')
            ]
            if matched:
                pdf_basename = max(matched, key=lambda f: os.path.getmtime(os.path.join(save_dir, f)))
        except OSError:
            pass

    # ファイル名に procedure_id が含まれる場合は補完
    if user_id and pdf_basename and not procedure_id:
        parts = pdf_basename.replace('.pdf', '').split('_')
        if len(parts) >= 4 and parts[0] == 'tensyutsu':
            try:
                procedure_id = int(parts[2])
            except (TypeError, ValueError):
                pass

    # ─── ③ ロードマップ表示時に documents/tasks を確実に作成 ──
    # 画面が見えているのに手続き管理に出ない原因の多くが、
    # documents 未登録（または tasks が無くFKで登録できない）なので、ここで整合させる。
    if user_id and procedure_id and pdf_basename and not selected_document_id:
        candidate_path = os.path.join(save_dir, pdf_basename)
        if os.path.exists(candidate_path):
            db = DatabaseManager()
            if db.connect():
                try:
                    # tasks が無いと documents のFKで弾かれるため、先にUPSERT
                    db.execute_query(
                        '''
                        INSERT INTO tasks (user_id, procedure_id, status, completed_at)
                        VALUES (%s, %s, 'completed', NOW())
                        ON DUPLICATE KEY UPDATE
                            status       = VALUES(status),
                            completed_at = NOW()
                        ''',
                        (user_id, procedure_id),
                    )

                    existing = db.fetch_one(
                        '''
                        SELECT id
                        FROM documents
                        WHERE user_id = %s AND procedure_id = %s AND file_name = %s
                        ORDER BY id DESC
                        LIMIT 1
                        ''',
                        (user_id, procedure_id, pdf_basename),
                    )

                    if existing and existing.get('id'):
                        selected_document_id = existing['id']
                    else:
                        try:
                            file_size = os.path.getsize(candidate_path)
                        except OSError:
                            file_size = None

                        inserted_id = db.execute_query(
                            '''
                            INSERT INTO documents (user_id, procedure_id, file_name, file_path, file_type, file_size)
                            VALUES (%s, %s, %s, %s, 'pdf', %s)
                            ''',
                            (user_id, procedure_id, pdf_basename, candidate_path, file_size),
                        )
                        if isinstance(inserted_id, int):
                            selected_document_id = inserted_id
                finally:
                    db.disconnect()

    if user_id and pdf_basename:
        if selected_document_id:
            pdf_url = url_for('main.serve_pdf', doc_id=selected_document_id)
        else:
            pdf_url = url_for('main.serve_generated_file', filename=pdf_basename)

    # pdf_basename に対応するプレビューPNGを探す
    preview_url = None
    if user_id and pdf_basename:
        png_fname = pdf_basename.replace('.pdf', '.png')
        png_path = os.path.join(save_dir, png_fname)
        if os.path.exists(png_path):
            preview_url = url_for('main.serve_generated_file', filename=png_fname)

    # 画面表示用の固有ロードマップIDを生成
    roadmap_display_id = _build_roadmap_display_id(
        user_id=user_id,
        procedure_id=procedure_id,
        flow_key=flow_key,
        pdf_basename=pdf_basename or '',
        document_id=selected_document_id,
    )

    return render_template(
        'main/roadmap.html',
        flow_key=flow_key,
        pdf_url=pdf_url,
        preview_url=preview_url,
        roadmap_display_id=roadmap_display_id,
        roadmap_document_id=selected_document_id,
        google_maps_api_key=os.getenv('GOOGLE_MAPS_API_KEY', '').strip(),
        roadmap_map_id=os.getenv('GOOGLE_MAPS_MAP_ID', '').strip(),
        roadmap_office_lat=34.6886227,
        roadmap_office_lng=135.5091314,
        roadmap_office_name='大阪市役所 1階 住民登録窓口',
        roadmap_office_address='大阪府大阪市中央区備後町1-1-1',
    )


@bp.route('/generate-pdf')
def generate_pdf():
    """DBから回答を取得してPDFに記入し返却する。"""
    user_id  = session.get('user_id')
    flow_key = request.args.get('flow_key', 'moving')
    procedure_id = FLOW_PROCEDURE_MAP.get(flow_key)

    if not user_id:
        return jsonify({'ok': False, 'error': 'ログインが必要です。'}), 401
    if not procedure_id:
        return jsonify({'ok': False, 'error': '対象の手続きが見つかりません。'}), 400

    template_path = os.path.abspath(_PDF_TEMPLATE)
    if not os.path.exists(template_path):
        return jsonify({'ok': False, 'error': 'PDFテンプレートが見つかりません。'}), 500

    db = DatabaseManager()
    if not db.connect():
        return jsonify({'ok': False, 'error': 'DB接続エラー。'}), 500

    try:
        # answers + pdf_field を結合して取得
        rows = db.fetch_all(
            '''
            SELECT q.pdf_field, a.answer_value
            FROM answers a
            JOIN questions q ON q.id = a.question_id
            WHERE a.user_id = %s
              AND a.procedure_id = %s
              AND q.pdf_field IS NOT NULL
            ''',
            (user_id, procedure_id),
        )
    finally:
        db.disconnect()

    answers = {row['pdf_field']: row['answer_value'] for row in (rows or [])}
    pdf_bytes = fill_moving_pdf(answers, template_path)

    return send_file(
        io.BytesIO(pdf_bytes),
        mimetype='application/pdf',
        as_attachment=True,
        download_name='転出届.pdf',
    )


@bp.route('/roadmap-creating')
def roadmap_creating():
    flow_key = request.args.get('flow_key', '')
    if flow_key not in FLOW_PROCEDURE_MAP:
        flow_key = 'moving'
    return render_template('main/roadmap-creating.html', flow_key=flow_key)


@bp.route('/question')
def question():
    flow_key = request.args.get('flow_key', '')
    if flow_key not in FLOW_PROCEDURE_MAP:
        flow_key = 'moving'
    procedure_id = FLOW_PROCEDURE_MAP.get(flow_key)
    questions_data = []

    if procedure_id:
        db = DatabaseManager()
        if db.connect():
            rows = db.fetch_all(
                'SELECT * FROM questions WHERE procedure_id = %s ORDER BY sort_order',
                (procedure_id,)
            )
            if rows:
                for q in rows:
                    options = []
                    if q['question_type'] == 'choice':
                        opts = db.fetch_all(
                            'SELECT * FROM question_options WHERE question_id = %s ORDER BY sort_order',
                            (q['id'],)
                        )
                        if opts:
                            options = [{
                                    'id':    o['id'],
                                    'label': o['option_label'],
                                    'override_next_question_id': o['override_next_question_id'],
                                } for o in opts]
                    questions_data.append({
                        'id':               q['id'],
                        'question':         q['question_text'],
                        'type':             q['question_type'],
                        'next_question_id': q['next_question_id'],
                        'pdf_field':        q.get('pdf_field'),
                        'options':          options,
                    })
            db.disconnect()

    return render_template(
        'main/question.html',
        questions_data=questions_data,
        flow_key=flow_key,
    )


@bp.route('/save-answers', methods=['POST'])
def save_answers():
    """質問への回答をDBに保存する。
    リクエストボディ(JSON):
      {
        "flow_key": str,
        "answers": [ {"questionId": int, "answer": str}, ... ]
      }
    """
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'ok': False, 'error': 'ログインが必要です。'}), 401

    data        = request.get_json(force=True, silent=True) or {}
    flow_key = data.get('flow_key', '')
    if flow_key not in FLOW_PROCEDURE_MAP:
        flow_key = 'moving'
    answers     = data.get('answers', [])
    procedure_id = FLOW_PROCEDURE_MAP.get(flow_key)

    if not procedure_id:
        return jsonify({'ok': False, 'error': '対象の手続きが見つかりません。'}), 400

    db = DatabaseManager()
    if not db.connect():
        return jsonify({'ok': False, 'error': 'DB接続エラー。'}), 500

    try:
        # ① tasks テーブルに UPSERT（手続き開始 / 完了更新）
        db.execute_query(
            '''
            INSERT INTO tasks (user_id, procedure_id, status, completed_at)
            VALUES (%s, %s, 'completed', NOW())
            ON DUPLICATE KEY UPDATE
                status       = 'completed',
                completed_at = NOW()
            ''',
            (user_id, procedure_id)
        )

        # ② 既存の回答を削除してからUPSERT（ルート切り替え時の残存回答を防ぐ）
        db.execute_query(
            'DELETE FROM answers WHERE user_id = %s AND procedure_id = %s',
            (user_id, procedure_id)
        )

        # ③ answers テーブルに INSERT
        for item in answers:
            q_id   = item.get('questionId')
            value  = item.get('answer', '')
            if q_id is None:
                continue
            db.execute_query(
                '''
                INSERT INTO answers (user_id, procedure_id, question_id, answer_value)
                VALUES (%s, %s, %s, %s)
                ''',
                (user_id, procedure_id, q_id, value)
            )

        # ④ PDF生成 → ファイル保存 → documents テーブルに記録
        template_path = os.path.abspath(_PDF_TEMPLATE)
        if os.path.exists(template_path):
            # DB から pdf_field つき回答を取得
            rows = db.fetch_all(
                '''
                SELECT q.pdf_field,
                       COALESCE(opt.option_label, a.answer_value) AS answer_value
                FROM answers a
                JOIN questions q ON q.id = a.question_id
                LEFT JOIN question_options opt
                       ON opt.question_id = a.question_id
                      AND opt.id = CAST(a.answer_value AS UNSIGNED)
                WHERE a.user_id = %s
                  AND a.procedure_id = %s
                  AND q.pdf_field IS NOT NULL
                ''',
                (user_id, procedure_id),
            )
            pdf_answers = {r['pdf_field']: r['answer_value'] for r in (rows or [])}
            pdf_bytes   = fill_moving_pdf(pdf_answers, template_path)

            # 保存先ディレクトリを作成
            save_dir = os.path.abspath(_PDF_GENERATED_DIR)
            os.makedirs(save_dir, exist_ok=True)

            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            file_name = f'tensyutsu_{user_id}_{procedure_id}_{timestamp}.pdf'
            file_path = os.path.join(save_dir, file_name)
            with open(file_path, 'wb') as f:
                f.write(pdf_bytes)

            # PDF 1ページ目をPNGプレビュー画像として保存
            try:
                import pymupdf
                doc_preview = pymupdf.open(file_path)
                page = doc_preview[0]
                mat = pymupdf.Matrix(2.0, 2.0)  # 2倍解像度
                pix = page.get_pixmap(matrix=mat)
                png_name = file_name.replace('.pdf', '.png')
                png_path = os.path.join(save_dir, png_name)
                pix.save(png_path)
                doc_preview.close()
            except Exception as e:
                print(f'[save_answers] PNG変換エラー: {e}')

            # documents テーブルに新規レコードとして追加
            db.execute_query(
                '''
                INSERT INTO documents (user_id, procedure_id, file_name, file_path, file_type, file_size)
                VALUES (%s, %s, %s, %s, 'pdf', %s)
                ''',
                (user_id, procedure_id, file_name, file_path, len(pdf_bytes)),
            )

        return jsonify({'ok': True})
    finally:
        db.disconnect()
        


@bp.route('/pdf/direct/<int:proc_id>')
def serve_pdf_direct(proc_id):
    """DB を介さず生成済み PDF を直接サーブする。"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'ok': False, 'error': 'ログインが必要です。'}), 401

    file_path = os.path.join(
        os.path.abspath(_PDF_GENERATED_DIR),
        f'tensyutsu_{user_id}_{proc_id}.pdf',
    )
    if not os.path.exists(file_path):
        return jsonify({'ok': False, 'error': 'ファイルが存在しません。'}), 404

    return send_file(
        file_path,
        mimetype='application/pdf',
        as_attachment=False,
        download_name=f'tensyutsu_{user_id}_{proc_id}.pdf',
    )


@bp.route('/pdf/<int:doc_id>')
def serve_pdf(doc_id):
    """保存済み PDF をインライン表示用に返す。"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'ok': False, 'error': 'ログインが必要です。'}), 401

    db = DatabaseManager()
    if not db.connect():
        return jsonify({'ok': False, 'error': 'DB接続エラー。'}), 500

    try:
        doc = db.fetch_one(
            'SELECT file_path, file_name FROM documents WHERE id = %s AND user_id = %s',
            (doc_id, user_id),
        )
    finally:
        db.disconnect()

    if not doc:
        return jsonify({'ok': False, 'error': 'ファイルが見つかりません。'}), 404

    file_path = os.path.abspath(doc['file_path'])
    save_dir = os.path.abspath(_PDF_GENERATED_DIR)
    if os.path.commonpath([save_dir, file_path]) != save_dir or not os.path.exists(file_path):
        return jsonify({'ok': False, 'error': 'ファイルが存在しません。'}), 404

    return send_file(
        file_path,
        mimetype='application/pdf',
        as_attachment=False,          # インライン表示
        download_name=doc['file_name'],
    )


@bp.route('/pdf/generated/<filename>')
def serve_generated_file(filename):
    """生成済み PDF / PNG をログイン本人のみへ配信する。"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'ok': False, 'error': 'ログインが必要です。'}), 401

    candidate = os.path.basename(filename)
    expected_prefix = f'tensyutsu_{user_id}_'
    if (
        candidate != filename
        or not candidate.startswith(expected_prefix)
        or not (candidate.endswith('.pdf') or candidate.endswith('.png'))
    ):
        return jsonify({'ok': False, 'error': 'アクセス権限がありません。'}), 403

    save_dir = os.path.abspath(_PDF_GENERATED_DIR)
    file_path = os.path.abspath(os.path.join(save_dir, candidate))
    if os.path.commonpath([save_dir, file_path]) != save_dir or not os.path.exists(file_path):
        return jsonify({'ok': False, 'error': 'ファイルが存在しません。'}), 404

    mimetype = 'application/pdf' if candidate.endswith('.pdf') else 'image/png'
    return send_file(
        file_path,
        mimetype=mimetype,
        as_attachment=False,
        download_name=candidate,
    )


@bp.route('/mypage')
def mypage():
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('auth.login'))

    profile_name = '未登録'
    profile_meta = '個人情報未登録'

    db = DatabaseManager()
    if db.connect():
        user = db.fetch_one(
            'SELECT l_name, f_name, gender, birth_date FROM users WHERE id = %s',
            (user_id,),
        )
        db.disconnect()

        if user:
            l_name = (user.get('l_name') or '').strip()
            f_name = (user.get('f_name') or '').strip()
            if l_name or f_name:
                profile_name = f'{l_name} {f_name}'.strip()

            gender = (user.get('gender') or '').strip()
            birth_date = (user.get('birth_date') or '').strip()
            age_text = ''

            if len(birth_date) == 8 and birth_date.isdigit():
                y = int(birth_date[0:4])
                m = int(birth_date[4:6])
                d = int(birth_date[6:8])
                try:
                    born = date(y, m, d)
                    today = date.today()
                    age = today.year - born.year - ((today.month, today.day) < (born.month, born.day))
                    age_text = f'{age}歳'
                except ValueError:
                    age_text = ''

            if gender and age_text:
                profile_meta = f'{gender}・{age_text}'
            elif gender:
                profile_meta = gender
            elif age_text:
                profile_meta = age_text

    return render_template(
        'main/mypage.html',
        profile_name=profile_name,
        profile_meta=profile_meta,
    )


@bp.route('/notifications')
def notifications():
    close_to = (request.args.get('close_to') or '').strip()
    if not close_to.startswith('/'):
        close_to = url_for('main.mypage')
    return render_template('main/notifications.html', notifications_close_url=close_to)


@bp.route('/history')
def history():
    close_to = (request.args.get('close_to') or '').strip()
    if not close_to.startswith('/'):
        close_to = url_for('main.mypage')
    return render_template('main/history.html', history_close_url=close_to)


@bp.route('/help')
def help_():
    close_to = (request.args.get('close_to') or '').strip()
    if not close_to.startswith('/'):
        close_to = url_for('main.mypage')
    return render_template('main/help.html', help_close_url=close_to)


@bp.route('/about')
def about():
    close_to = (request.args.get('close_to') or '').strip()
    if not close_to.startswith('/'):
        close_to = url_for('main.mypage')
    return render_template('main/about.html', about_close_url=close_to)


@bp.route('/facility')
def facility():
    return render_template(
        'main/facility.html',
        title='施設',
        google_maps_api_key=os.getenv('GOOGLE_MAPS_API_KEY', '').strip(),
        facility_lat=34.6937377,
        facility_lng=135.5021651,
        facility_name='大阪市役所',
        facility_address='〒530-8201 大阪府大阪市北区中之島1丁目3-20',
    )


@bp.route('/compleate')
def compleate():
    return render_template('main/compleate.html')


@bp.route('/flow')
def flow_redirect():
    return redirect(url_for('procedure.flow'))
