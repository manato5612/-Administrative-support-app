from flask import render_template, request, redirect, url_for, session
from werkzeug.security import check_password_hash

from app.blueprints.auth import bp
from app.db_set import DatabaseManager


@bp.route('/login', methods=['GET', 'POST'])
def login():
    error = None

    if request.method == 'POST':
        email    = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        if not email or not password:
            return render_template('auth/login.html', error='メールアドレスとパスワードを入力してください。')

        db = DatabaseManager()
        if not db.connect():
            return render_template('auth/login.html', error='サーバーエラーが発生しました。しばらくしてから再試行してください。')

        user = db.fetch_one('SELECT id, pass_hash, f_name FROM users WHERE email = %s', (email,))
        db.disconnect()

        if user is None or not check_password_hash(user['pass_hash'], password):
            return render_template('auth/login.html', error='メールアドレスまたはパスワードが正しくありません。')

        session.clear()
        session['user_id'] = user['id']
        is_first_login = not (user.get('f_name') or '').strip()
        if is_first_login:
            return redirect(url_for('account.first_login_welcome'))
        return redirect(url_for('procedure.list_'))

    return render_template('auth/login.html')


@bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))
