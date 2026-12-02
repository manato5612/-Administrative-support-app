from . import db
from datetime import datetime
from sqlalchemy.dialects.mysql import ENUM, TIMESTAMP

# 1. ユーザー
class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    phone_number = db.Column(db.String(13))
    email = db.Column(db.String(255), nullable=False, unique=True)
    pass_hash = db.Column(db.String(255), nullable=False)
    f_name = db.Column(db.String(50))
    f_name_fu = db.Column(db.String(50))
    l_name = db.Column(db.String(50))
    l_name_fu = db.Column(db.String(50))
    birth_date = db.Column(db.String(8))
    gender = db.Column(db.String(1))
    post_code = db.Column(db.String(10))
    address = db.Column(db.Text)
    is_verified = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# 2. メール認証トークン
class EmailVerification(db.Model):
    __tablename__ = 'email_verifications'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    token_hash = db.Column(db.String(255), nullable=False, unique=True)
    expires_at = db.Column(db.DateTime, nullable=False)
    used_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# 4. 手続き
class Procedure(db.Model):
    __tablename__ = 'procedures'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    pdf_path = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# 5. 質問
class Question(db.Model):
    __tablename__ = 'questions'
    id = db.Column(db.Integer, primary_key=True)
    procedure_id = db.Column(db.Integer, db.ForeignKey('procedures.id', ondelete='CASCADE'), nullable=False)
    question_text = db.Column(db.Text, nullable=False)
    question_type = db.Column(ENUM('choice', 'text', 'date', 'number'), default='text')
    next_question_id = db.Column(db.Integer, nullable=True)
    question_situation = db.Column(db.Integer, default=0)
    sort_order = db.Column(db.Integer, default=0)
    pdf_field = db.Column(db.String(100), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# 6. 選択肢
class QuestionOption(db.Model):
    __tablename__ = 'question_options'
    id = db.Column(db.Integer, primary_key=True)
    question_id = db.Column(db.Integer, db.ForeignKey('questions.id', ondelete='CASCADE'), nullable=False)
    option_label = db.Column(db.String(255), nullable=False)
    override_next_question_id = db.Column(db.Integer, nullable=True)
    sort_order = db.Column(db.Integer, default=0)

# 7. タスク（進捗管理）
class Task(db.Model):
    __tablename__ = 'tasks'
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), primary_key=True)
    procedure_id = db.Column(db.Integer, db.ForeignKey('procedures.id'), primary_key=True)
    current_question_id = db.Column(db.Integer, db.ForeignKey('questions.id', ondelete='SET NULL'), nullable=True)
    status = db.Column(ENUM('in_progress', 'completed', 'cancelled'), default='in_progress')
    last_interacted_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    completed_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# 8. 回答
class Answer(db.Model):
    __tablename__ = 'answers'
    user_id = db.Column(db.Integer, primary_key=True)
    procedure_id = db.Column(db.Integer, nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey('questions.id'), primary_key=True)
    answer_value = db.Column(db.Text)
    answered_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 複合外部キーの制約（Taskテーブルへの参照）
    __table_args__ = (
        db.ForeignKeyConstraint(
            ['user_id', 'procedure_id'],
            ['tasks.user_id', 'tasks.procedure_id'],
            ondelete='CASCADE'
        ),
    )

# 9. 書類
class Document(db.Model):
    __tablename__ = 'documents'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    procedure_id = db.Column(db.Integer, nullable=False)
    file_name = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(500), nullable=False)
    file_type = db.Column(db.String(50), default='pdf')
    file_size = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    __table_args__ = (
        db.ForeignKeyConstraint(
            ['user_id', 'procedure_id'],
            ['tasks.user_id', 'tasks.procedure_id'],
            ondelete='CASCADE'
        ),
    )