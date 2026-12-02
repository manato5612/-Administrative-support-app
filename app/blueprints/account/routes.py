from flask import render_template, request, session, redirect, url_for, flash
from werkzeug.security import generate_password_hash

from app.blueprints.account import bp
from app.db_set import DatabaseManager


@bp.route('/new-account')
def new_account():

    return render_template('account/new-account.html')


@bp.route('/first-login-welcome')
def first_login_welcome():
    return render_template('account/first-login-welcome.html')


@bp.route('/personal-info', methods=['GET', 'POST'])
def personal_info():
    return render_template('account/personal-info.html')


@bp.route('/save-account', methods=['POST'])
def save_account():
    # 確認画面を経由していない直接POSTは受け付けない
    if not session.get('_account_confirmation_ready'):
        return redirect(url_for('account.new_account'))

    email    = session.get('_account_email', '').strip()
    password = session.get('_account_password', '').strip()
    # 確認画面で変更されたチェック状態を反映
    session['_account_newsletter'] = request.form.get('newsletter') == '1'

    if not email or not password:
        return redirect(url_for('account.new_account'))

    pass_hash = generate_password_hash(password)

    db = DatabaseManager()
    ok = db.connect()
    if not ok:
        print(f"[save_account] DB接続失敗: host={db.host} user={db.user} db={db.db}")
        return _render_account_confirmation_with_error(
            'DBに接続できませんでした。サーバー管理者にお知らせください。'
        )

    existing = db.fetch_one('SELECT id FROM users WHERE email = %s', (email,))
    if existing:
        db.disconnect()
        return _render_account_confirmation_with_error(
            'このメールアドレスはすでに登録されています。'
        )

    new_user_id = db.execute_query(
        'INSERT INTO users (email, pass_hash) VALUES (%s, %s)',
        (email, pass_hash)
    )
    detail = getattr(db, 'last_error', '')
    db.disconnect()

    if not new_user_id:
        print(f"[save_account] INSERT失敗: email={email} detail={detail}")
        return _render_account_confirmation_with_error(
            f'登録中にエラーが発生しました。{detail}'
        )

    session['user_id'] = new_user_id
    return redirect(url_for('account.new_account_registration_complete'))


def _render_account_confirmation_with_error(error_msg):
    email            = session.get('_account_email', '')
    password         = session.get('_account_password', '')
    password_confirm = session.get('_account_password_confirm', '')
    newsletter       = session.get('_account_newsletter', False)
    return render_template(
        'account/new-account-confirmation.html',
        email=email,
        password=password,
        password_confirm=password_confirm,
        newsletter=newsletter,
        error=error_msg,
    )


@bp.route('/id-verification', methods=['GET', 'POST'])
def id_verification():
    if request.method == 'POST':
        personal_fields = [
            'last_name',
            'first_name',
            'last_name_kana',
            'first_name_kana',
            'phone_number',
            'birth_date',
            'gender',
            'postal_code',
            'prefecture',
            'address_line',
        ]
        for field in personal_fields:
            session[f'_personal_{field}'] = request.form.get(field, '').strip()
    return render_template('account/id-verification.html')


@bp.route('/registration-confirmation', methods=['GET', 'POST'])
@bp.route('/new-account-registration-confirmation', methods=['GET', 'POST'])
def new_account_registration_confirmation():
    if request.method == 'POST':
        personal_fields = [
            'last_name',
            'first_name',
            'last_name_kana',
            'first_name_kana',
            'phone_number',
            'birth_date',
            'gender',
            'postal_code',
            'prefecture',
            'address_line',
        ]
        for field in personal_fields:
            session[f'_personal_{field}'] = request.form.get(field, '').strip()
        posted_doc_type = request.form.get('doc_type', '').strip()
        if posted_doc_type:
            session['_id_doc_type'] = posted_doc_type
        # ---------- DB 保存 ----------
        phone_number = session.get('_personal_phone_number', '').strip()
        gender = session.get('_personal_gender', '').strip()
        birth_date = session.get('_personal_birth_date', '').strip()
        email     = session.get('_account_email', '').strip()
        password  = session.get('_account_password', '').strip()
        f_name    = session.get('_personal_first_name', '').strip()
        f_name_fu = session.get('_personal_first_name_kana', '').strip()
        l_name    = session.get('_personal_last_name', '').strip()
        l_name_fu = session.get('_personal_last_name_kana', '').strip()
        post_code = session.get('_personal_postal_code', '').strip()
        address   = ' '.join(filter(None, [
            session.get('_personal_prefecture', '').strip(),
            session.get('_personal_address_line', '').strip(),
        ]))
        # print(email)
        # print(password)

        # if not email or not password:
        #     return redirect(url_for('account.new_account'))
        # pass_hash = generate_password_hash(password)

        db = DatabaseManager()
        if not db.connect():
            return _render_confirmation_with_error(
                'DBに接続できませんでした。サーバー管理者にお知らせください。'
            )
        print("メアドチェック前")
        # メールアドレス重複チェック
        existing = db.fetch_one(
            'SELECT id FROM users WHERE email = %s',
            (email,)
        )
        print("メアドチェック後")
        def _render_confirmation_with_error(error_msg):
            """  エラー時に確認画面へ戸る内部ヘルパー """
            _doc_type = session.get('_id_doc_type', 'license')
            _doc_type_labels = {
                'license': '運転免許証',
                'record': '運転経歴証明書',
                'passport': 'パスポート',
                'mynumber': 'マイナンバーカード',
                'residence': '在留カード',
            }
            _personal_data = {
                'last_name':       session.get('_personal_last_name', ''),
                'first_name':      session.get('_personal_first_name', ''),
                'last_name_kana':  session.get('_personal_last_name_kana', ''),
                'first_name_kana': session.get('_personal_first_name_kana', ''),
                'phone_number':    session.get('_personal_phone_number', ''),
                'birth_date':      session.get('_personal_birth_date', ''),
                'gender':          session.get('_personal_gender', ''),
                'postal_code':     session.get('_personal_postal_code', ''),
                'prefecture':      session.get('_personal_prefecture', ''),
                'address_line':    session.get('_personal_address_line', ''),
            }
            return render_template(
                'account/new-account-registration-confirmation.html',
                personal_data=_personal_data,
                doc_type=_doc_type,
                doc_type_label=_doc_type_labels.get(_doc_type, '運転免許証'),
                error=error_msg,
            )
        if existing and existing['id'] != session['user_id']:
            db.disconnect()
            return _render_confirmation_with_error(
                'このメールアドレスはすでに登録されています。'
            )
        print(f"ユーザーID{session['user_id']}")
        print(f"電話番号{phone_number}")
        print(f"生年月日{birth_date}")
        print(f"性別{gender}")
        updated = db.execute_query(
            '''
            UPDATE users 
            SET phone_number =%s, f_name = %s, f_name_fu =%s, l_name =%s, l_name_fu =%s, post_code =%s, address =%s,gender = %s,birth_date = %s
            WHERE id = %s
            ''',
            (phone_number, f_name, f_name_fu, l_name, l_name_fu, post_code, address,gender,birth_date,session['user_id'])
        )
        detail = getattr(db, 'last_error', '')
        # 既存DBに gender/birth_date カラムがない環境向けフォールバック
        if not updated and ("Unknown column 'gender'" in detail or "Unknown column 'birth_date'" in detail):
            updated = db.execute_query(
                '''
                UPDATE users
                SET phone_number = %s, f_name = %s, f_name_fu = %s, l_name = %s, l_name_fu = %s, post_code = %s, address = %s
                WHERE id = %s
                ''',
                (phone_number, f_name, f_name_fu, l_name, l_name_fu, post_code, address, session['user_id'])
            )
            detail = getattr(db, 'last_error', '')
        db.disconnect()

        if not updated:
            return _render_confirmation_with_error(
                f'登録中にエラーが発生しました。もう一度お試しください。{detail}'
            )

        # 不要な一時データを削除
        for key in list(session.keys()):
            if key.startswith('_account_') or key.startswith('_personal_') or key == '_id_doc_type':
                session.pop(key, None)

        return redirect(url_for('account.new_account_personal_id_complete'))

    doc_type = (request.values.get('doc_type') or session.get('_id_doc_type') or 'license').strip()
    session['_id_doc_type'] = doc_type

    doc_type_labels = {
        'license': '運転免許証',
        'record': '運転経歴証明書',
        'passport': 'パスポート',
        'mynumber': 'マイナンバーカード',
        'residence': '在留カード',
    }

    personal_data = {
        'last_name': session.get('_personal_last_name', ''),
        'first_name': session.get('_personal_first_name', ''),
        'last_name_kana': session.get('_personal_last_name_kana', ''),
        'first_name_kana': session.get('_personal_first_name_kana', ''),
        'phone_number': session.get('_personal_phone_number', ''),
        'birth_date': session.get('_personal_birth_date', ''),
        'gender': session.get('_personal_gender', ''),
        'postal_code': session.get('_personal_postal_code', ''),
        'prefecture': session.get('_personal_prefecture', ''),
        'address_line': session.get('_personal_address_line', ''),
    }

    return render_template(
        'account/new-account-registration-confirmation.html',
        personal_data=personal_data,
        doc_type=doc_type,
        doc_type_label=doc_type_labels.get(doc_type, '運転免許証'),
    )


@bp.route('/new-account-registration-complete')
def new_account_registration_complete():
    return render_template('account/new-account-registration-complete.html')

@bp.route('/new-account-personal-id-complete')
def new_account_personal_id_complete():
    return render_template('account/new-account-personal-id-complete.html')


@bp.route('/new-account-confirmation', methods=['GET', 'POST'])
def new_account_confirmation():
    email = None
    password_mask = '•••••••••••'
    password = ''
    password_confirm = ''
    newsletter = False

    if request.method == 'POST':
        email = request.form.get('email', '')
        password = request.form.get('password', '')
        password_confirm = request.form.get('password_confirm', '')
        newsletter = request.form.get('newsletter') == '1'
        session['_account_email'] = email
        session['_account_password'] = password
        session['_account_password_confirm'] = password_confirm
        session['_account_newsletter'] = newsletter
        session['_account_confirmation_ready'] = True
        # PRGパターン: POST後はGETにリダイレクトして確認画面を表示
        return redirect(url_for('account.new_account_confirmation'))
    else:
        email = session.get('_account_email', '')
        password = session.get('_account_password', '')
        password_confirm = session.get('_account_password_confirm', '')
        newsletter = session.get('_account_newsletter', False)
        if not email or not password:
            return redirect(url_for('account.new_account'))
        if password:
            password_mask = '•••••••••••'

    return render_template(
        'account/new-account-confirmation.html',
        email=email,
        password=password,
        password_confirm=password_confirm,
        password_mask=password_mask,
        newsletter=newsletter,
    )

@bp.route('/personal-info-check')
def personal_info_check():
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('auth.login'))

    account_email = ''
    password_status = '未登録'

    db = DatabaseManager()
    if db.connect():
        user = db.fetch_one(
            'SELECT email, pass_hash FROM users WHERE id = %s',
            (user_id,)
        )
        db.disconnect()
        if user:
            account_email = (user.get('email') or '').strip()
            password_status = '登録完了' if (user.get('pass_hash') or '').strip() else '未登録'

    personal_data = {
        'last_name': session.get('_personal_last_name', ''),
        'first_name': session.get('_personal_first_name', ''),
        'last_name_kana': session.get('_personal_last_name_kana', ''),
        'first_name_kana': session.get('_personal_first_name_kana', ''),
        'phone_number': session.get('_personal_phone_number', ''),
        'birth_date': session.get('_personal_birth_date', ''),
        'gender': session.get('_personal_gender', ''),
        'postal_code': session.get('_personal_postal_code', ''),
        'prefecture': session.get('_personal_prefecture', ''),
        'address_line': session.get('_personal_address_line', ''),
    }

    return render_template(
        'account/mypage-acount.html',
        account_email=account_email,
        password_status=password_status,
        personal_data=personal_data
    )
