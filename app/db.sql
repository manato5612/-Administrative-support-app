-- ============================================================
--  team5 データベース設計
--  最終更新: 2026-02-26
-- ============================================================

DROP DATABASE IF EXISTS team5;
CREATE DATABASE team5 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE team5;

-- ============================================================
-- 1. ユーザー
--    機能: アカウント作成 / ログイン
-- ============================================================
CREATE TABLE users (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    -- 電話番号（先頭0保持・ハイフン入力対応のため文字列で保持）
    phone_number VARCHAR(13),
    -- ログイン用メールアドレス
    email         VARCHAR(255) NOT NULL UNIQUE,
    -- bcrypt 等でハッシュ化したパスワード
    pass_hash     VARCHAR(255) NOT NULL,
    -- 名名フリガナ
    f_name        VARCHAR(50),
    f_name_fu     VARCHAR(50),
    -- 姓姓フリガナ
    l_name        VARCHAR(50),
    l_name_fu     VARCHAR(50),
    -- 生年月日
    birth_date VARCHAR(8),
    -- 性別
    gender VARCHAR(1),
    -- 住所
    post_code     VARCHAR(10),
    address       TEXT,
    -- メール認証済みフラグ（0=未認証, 1=認証済み）
    is_verified   BOOLEAN DEFAULT FALSE,
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- ============================================================
-- 2. メール認証トークン
--    機能: アカウント作成時のメールアドレス確認
-- ============================================================
CREATE TABLE email_verifications (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    user_id    INT NOT NULL,
    -- SHA-256 等でハッシュ化したトークン
    token_hash VARCHAR(255) NOT NULL UNIQUE,
    expires_at DATETIME NOT NULL,
    -- 使用済み日時（NULL=未使用）
    used_at    DATETIME DEFAULT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ============================================================
-- 3. パスワードリセットトークン
--    機能: パスワードリセット
-- ============================================================
CREATE TABLE password_reset_tokens (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    user_id    INT NOT NULL,
    -- SHA-256 等でハッシュ化したトークン
    token_hash VARCHAR(255) NOT NULL UNIQUE,
    expires_at DATETIME NOT NULL,
    -- 使用済み日時（NULL=未使用）
    used_at    DATETIME DEFAULT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ============================================================
-- 4. 手続き
--    例: 転出届、転入届 など
-- ============================================================
CREATE TABLE procedures (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    description TEXT,
    pdf_path VARCHAR(255) DEFAULT NULL,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================
-- 5. 質問
--    機能: 質問内容を保存 / 条件分岐に対応
-- ============================================================
CREATE TABLE questions (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    procedure_id     INT NOT NULL,
    -- 質問文
    question_text    TEXT NOT NULL,
    -- 質問タイプ: choice=選択式, text=テキスト, date=和暦日付, date_western=西暦日付, number=数値
    question_type    ENUM('choice', 'text', 'date', 'date_western', 'number') DEFAULT 'text',
    -- 分岐なしの場合の次の質問ID（NULL = 終了）
    next_question_id INT DEFAULT NULL,
    -- 表示条件（0=全員, 1=日本国籍のみ, 2=外国籍のみ 等）
    question_situation INT DEFAULT 0,
    -- 表示順
    sort_order       INT DEFAULT 0,
    -- PDFフォームのフィールド名（NULL=PDF出力なし）
    pdf_field        VARCHAR(100) DEFAULT NULL,
    created_at       TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (procedure_id) REFERENCES procedures(id) ON DELETE CASCADE
);

-- ============================================================
-- 6. 選択肢（条件分岐の定義）
--    choice タイプの質問に対応
-- ============================================================
CREATE TABLE question_options (
    id                        INT AUTO_INCREMENT PRIMARY KEY,
    question_id               INT NOT NULL,
    -- 選択肢ラベル（例: 「大阪市内で引越し」「海外へ」）
    option_label              VARCHAR(255) NOT NULL,
    -- この選択肢を選んだ場合の次の質問ID（NULL = questions.next_question_id に従う）
    override_next_question_id INT DEFAULT NULL,
    sort_order                INT DEFAULT 0,
    FOREIGN KEY (question_id) REFERENCES questions(id) ON DELETE CASCADE
);

-- ============================================================
-- 7. タスク（手続きの進捗管理）
--    機能: 途中でやめてもそこから再開できる
-- ============================================================
CREATE TABLE tasks (
    user_id             INT NOT NULL,
    procedure_id        INT NOT NULL,
    -- 現在どの質問で止まっているか（再開用）
    current_question_id INT DEFAULT NULL,
    -- 進捗ステータス
    status              ENUM('in_progress', 'completed', 'cancelled') DEFAULT 'in_progress',
    -- 最終操作日時
    last_interacted_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    -- 完了日時
    completed_at        DATETIME DEFAULT NULL,
    created_at          TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (user_id, procedure_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (procedure_id) REFERENCES procedures(id),
    FOREIGN KEY (current_question_id) REFERENCES questions(id) ON DELETE SET NULL
);

-- ============================================================
-- 8. 回答
--    機能: 回答した質問を保存する
-- ============================================================
CREATE TABLE answers (
    user_id      INT NOT NULL,
    procedure_id INT NOT NULL,
    question_id  INT NOT NULL,
    -- ユーザーが入力選択した内容
    answer_value TEXT,
    answered_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (user_id, question_id),
    FOREIGN KEY (user_id, procedure_id) REFERENCES tasks(user_id, procedure_id) ON DELETE CASCADE,
    FOREIGN KEY (question_id) REFERENCES questions(id)
);

-- ============================================================
-- 9. 書類（生成保存した PDF 等）
--    機能: 書類を保存する
-- ============================================================
CREATE TABLE documents (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    user_id      INT NOT NULL,
    procedure_id INT NOT NULL,
    -- ファイル名（表示用）
    file_name    VARCHAR(255) NOT NULL,
    -- サーバー上のファイルパス or ストレージキー
    file_path    VARCHAR(500) NOT NULL,
    -- ファイル種別（pdf, png 等）
    file_type    VARCHAR(50) DEFAULT 'pdf',
    -- ファイルサイズ（バイト）
    file_size    INT,
    created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id, procedure_id) REFERENCES tasks(user_id, procedure_id) ON DELETE CASCADE
);

-- ============================================================
-- 10. 通知
-- ============================================================
CREATE TABLE notifications (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    title          VARCHAR(200) NOT NULL,
    content        TEXT NOT NULL,
    category       ENUM('アップデート', '法改正', 'メンテナンス'),
    -- TRUE=全ユーザー向け, FALSE=特定ユーザー向け
    is_global      BOOLEAN DEFAULT TRUE,
    target_user_id INT DEFAULT NULL,
    created_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (target_user_id) REFERENCES users(id) ON DELETE SET NULL,
    CONSTRAINT chk_target_user CHECK (is_global = TRUE OR target_user_id IS NOT NULL)
);

-- ============================================================
-- 11. お問い合わせ
-- ============================================================
CREATE TABLE inquiries (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    user_id       INT,
    -- 問い合わせ時点のメールアドレス（退会後も残す）
    email_at_time VARCHAR(255),
    subject       VARCHAR(255),
    body          TEXT,
    status        ENUM('未対応', '回答済み') DEFAULT '未対応',
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);

-- ============================================================
-- サンプルデータ
-- ============================================================

-- 手続き
INSERT INTO procedures (name, description) VALUES
    -- 妊娠・出産
    ('妊娠届',           '妊娠した際に提出する届出（母子手帳の交付など）'),
    ('出生届',           '子どもが生まれた際に提出する届出'),
    ('児童手当申請',     '児童手当の新規申請'),
    -- 子育て・教育
    ('保育園入園申請',   '保育園への入園を申請する手続き'),
    ('小学校入学手続き', '小学校入学に関する手続き'),
    -- 結婚・離婚
    ('婚姻届',           '婚姻の届出'),
    ('離婚届',           '離婚の届出'),
    -- 引っ越し
    ('転出届',           '他の市区町村または海外へ引越しする際に提出する届出'),
    ('転入届',           '他の市区町村から引越してきた際に提出する届出'),
    ('転居届',           '同一市区町村内での引越しの届出'),
    -- 就職・退職
    ('国民健康保険加入', '退職後などに国民健康保険へ加入する手続き'),
    ('国民年金加入',     '退職後などに国民年金第1号被保険者になる手続き'),
    ('雇用保険申請',     '失業給付の申請手続き'),
    -- ご不幸
    ('死亡届',           '家族が亡くなった際に提出する届出'),
    ('火葬許可申請',     '火葬を行う際に必要な許可申請'),
    ('年金受給停止',     '受給者が死亡した際の年金停止手続き');

-- 質問（転出届: procedure_id=1）
-- question_situation: 0=全員, 1=日本国籍のみ, 2=外国籍のみ
-- pdf_field: PDFフォームのフィールド名
INSERT INTO questions (id, procedure_id, question_text, question_type, next_question_id, question_situation, sort_order, pdf_field) VALUES
(1,  1, '異動（引越し）年月日を教えてください',     'date',   2,    0,  1,  'transfer_date'),
(2,  1, '届出年月日を教えてください',               'date',   3,    0,  2,  'report_date'),
(3,  1, '引越し先の郵便番号',                       'text',   4,    0,  3,  'new_postal_code'),
(4,  1, '引越し先の住所',                           'text',   160,  0,  4,  'new_address'),
(5,  1, '引越し先の世帯主氏名',                     'text',   6,    0,  5,  'new_head_name'),
(6,  1, '今までの住所の郵便番号',                   'text',   7,    0,  6,  'old_postal_code'),
(7,  1, '今までの住所',                             'text',   161,  0,  7,  'old_address'),
(8,  1, '今までの住所の世帯主氏名',                 'text',   9,    0,  8,  'old_head_name'),
(9,  1, '国籍を選択してください',                   'choice', NULL, 0,  9,  'nationality'),
-- 日本国籍ルート
(10, 1, '本籍地を教えてください',                   'text',   11,   1, 10, 'domicile'),
(11, 1, '筆頭者氏名',                               'text',   12,   0, 11, 'head_name'),
-- 外国籍ルート
(20, 1, '在留カード番号',                           'text',   21,   2, 20, 'residence_card_number'),
(21, 1, '在留資格',                                 'choice', 22,   2, 21, 'residence_status'),
(25, 1, '在留資格を入力してください',               'text',   22,   2, 25, 'residence_status'),
(22, 1, '在留期間',                                 'choice',        23,   2, 22, 'residence_period'),
(23, 1, '在留期間の満了日',                         'date_western',  235,   2, 23, 'residence_expiry_date'),
-- 共通続き
(12, 1, '届出人氏名',                               'text',   13,   0, 30, 'reporter_name'),
(13, 1, '昼間の連絡先（携帯電話）',                 'text',   230,  0, 31, 'contact_phone'),
(14, 1, '同時に転出する方の人数を選択してください', 'choice', NULL, 0, 32, 'family_count');

-- 国籍分岐の選択肢
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order) VALUES
(9, '日本国籍', 10, 1),
(9, '外国籍',   20, 2);

-- 在留資格の選択肢（Q21）
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order) VALUES
(21, '永住者',                       235,  1),
(21, '特別永住者',                   235,  2),
(21, '日本人の配偶者等',            NULL,  3),
(21, '永住者の配偶者等',            NULL,  4),
(21, '定住者',                      NULL,  5),
(21, '技術・人文知識・国際業務',    NULL,  6),
(21, '特定技能',                    NULL,  7),
(21, '技能実習',                    NULL,  8),
(21, '留学',                        NULL,  9),
(21, '家族滞在',                    NULL, 10),
(21, '高度専門職',                  NULL, 11),
(21, '経営・管理',                  NULL, 12),
(21, 'その他',                      25, 13);

-- 本人 在留期間の選択肢（Q22）
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order) VALUES
(22, '5年',    NULL, 1),
(22, '3年',    NULL, 2),
(22, '1年',    NULL, 3),
(22, '6か月',  NULL, 4),
(22, '4か月',  NULL, 5),
(22, '3か月',  NULL, 6),
(22, '30日',   NULL, 7),
(22, '15日',   NULL, 8);

-- 届出人数の選択肢（行1=本人のため同時転出者は最大4名）
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order) VALUES
(14, '本人のみ（0人）', NULL, 1),
(14, '1名',              50,  2),
(14, '2名',              55,  3),
(14, '3名',              65,  4),
(14, '4名',              80,  5);

-- ============================================================
-- 本人（届出者）行1 情報 Q230-Q235
-- Q13(電話)の次に来る。フリガナ・氏名・生年月日・性別・在留区分・国籍
-- ============================================================
INSERT INTO questions (id, procedure_id, question_text, question_type, next_question_id, question_situation, sort_order, pdf_field) VALUES
(230, 1, '本人のフリガナ（姓 名）',             'text',         231, 0, 230, 'applicant_furigana'),
(231, 1, '本人の氏名（姓 名）',                 'text',         232, 0, 231, 'applicant_name'),
(232, 1, '本人の生年月日',                      'date_western', 233, 0, 232, 'applicant_dob'),
(233, 1, '本人の性別',                          'choice',        14, 0, 233, 'applicant_gender'),
(234, 1, '本人：外国籍ですか？',                'choice',        14, 0, 234, NULL),
(235, 1, '本人の国籍・地域',                    'text',         275, 0, 235, 'applicant_nationality');

-- 本人 性別の選択肢
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order) VALUES
(233, '男', NULL, 1),
(233, '女', NULL, 2);

-- 本人 外国籍ゲートの選択肢（日本国籍→Q14, 外国籍→Q235①国籍）
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order) VALUES
(234, '日本国籍', NULL, 1),
(234, '外国籍',   235,  2);

-- ============================================================
-- ③ 在留区分タイプ質問（Q260-Q274）← ①国籍の直後、②カードの直前
-- ============================================================
INSERT INTO questions (id, procedure_id, question_text, question_type, next_question_id, question_situation, sort_order, pdf_field) VALUES
-- 1名パス
(260, 1, '1人目：在留区分（法30条の45の区分）', 'choice', 170, 0, 260, 'member1_legal_status'),
-- 2名パス
(261, 1, '1人目：在留区分（法30条の45の区分）', 'choice', 171, 0, 261, 'member1_legal_status'),
(262, 1, '2人目：在留区分（法30条の45の区分）', 'choice', 172, 0, 262, 'member2_legal_status'),
-- 3名パス
(263, 1, '1人目：在留区分（法30条の45の区分）', 'choice', 173, 0, 263, 'member1_legal_status'),
(264, 1, '2人目：在留区分（法30条の45の区分）', 'choice', 174, 0, 264, 'member2_legal_status'),
(265, 1, '3人目：在留区分（法30条の45の区分）', 'choice', 175, 0, 265, 'member3_legal_status'),
-- 4名パス
(266, 1, '1人目：在留区分（法30条の45の区分）', 'choice', 176, 0, 266, 'member1_legal_status'),
(267, 1, '2人目：在留区分（法30条の45の区分）', 'choice', 177, 0, 267, 'member2_legal_status'),
(268, 1, '3人目：在留区分（法30条の45の区分）', 'choice', 178, 0, 268, 'member3_legal_status'),
(269, 1, '4人目：在留区分（法30条の45の区分）', 'choice', 179, 0, 269, 'member4_legal_status'),
-- 5名パス
(270, 1, '1人目：在留区分（法30条の45の区分）', 'choice', 180, 0, 270, 'member1_legal_status'),
(271, 1, '2人目：在留区分（法30条の45の区分）', 'choice', 181, 0, 271, 'member2_legal_status'),
(272, 1, '3人目：在留区分（法30条の45の区分）', 'choice', 182, 0, 272, 'member3_legal_status'),
(273, 1, '4人目：在留区分（法30条の45の区分）', 'choice', 183, 0, 273, 'member4_legal_status'),
(274, 1, '5人目：在留区分（法30条の45の区分）', 'choice', 184, 0, 274, 'member5_legal_status');

-- Q260-Q274 の選択肢（特別永住者 / 中長期在留者 → 次のカード質問へ、override不要）
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order)
SELECT q.qid, r.option_label, NULL, r.sort_order
FROM (
    SELECT 260 AS qid UNION ALL SELECT 261 UNION ALL SELECT 262 UNION ALL SELECT 263 UNION ALL
    SELECT 264 UNION ALL SELECT 265 UNION ALL SELECT 266 UNION ALL SELECT 267 UNION ALL
    SELECT 268 UNION ALL SELECT 269 UNION ALL SELECT 270 UNION ALL SELECT 271 UNION ALL
    SELECT 272 UNION ALL SELECT 273 UNION ALL SELECT 274
) q
JOIN (
    SELECT '特別永住者'   AS option_label, 1 AS sort_order UNION ALL
    SELECT '中長期在留者',                2
) r;

-- 本人 ③在留区分タイプ（Q275）← ①国籍(Q235)の直後 → Q14
INSERT INTO questions (id, procedure_id, question_text, question_type, next_question_id, question_situation, sort_order, pdf_field) VALUES
(275, 1, '本人の在留区分（法30条の45の区分）', 'choice', 11, 0, 275, 'applicant_legal_status');

INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order) VALUES
(275, '特別永住者',   NULL, 1),
(275, '中長期在留者', NULL, 2);

-- ============================================================
-- 同時転出者 質問チェーン（Q50-Q124）
-- 人数ごとに独立したパスを持ち、pdf_field を memberN_* で統一
-- ============================================================
INSERT INTO questions (id, procedure_id, question_text, question_type, next_question_id, question_situation, sort_order, pdf_field) VALUES
-- ── 1名パス (Q50-Q54) ──
(50,  1, '1人目：フリガナ（姓 名）',     'text',         51,   0,  50, 'member1_furigana'),
(51,  1, '1人目：氏名（姓 名）',         'text',         52,   0,  51, 'member1_name'),
(52,  1, '1人目：生まれた日',            'date_western', 53,   0,  52, 'member1_dob'),
(53,  1, '1人目：世帯主との続柄',        'choice',       54,   0,  53, 'member1_relation'),
(54,  1, '1人目：性別',                  'choice',       130,  0,  54, 'member1_gender'),
-- ── 2名パス (Q55-Q64) ──
(55,  1, '1人目：フリガナ（姓 名）',     'text',         56,   0,  55, 'member1_furigana'),
(56,  1, '1人目：氏名（姓 名）',         'text',         57,   0,  56, 'member1_name'),
(57,  1, '1人目：生まれた日',            'date_western', 58,   0,  57, 'member1_dob'),
(58,  1, '1人目：世帯主との続柄',        'choice',       59,   0,  58, 'member1_relation'),
(59,  1, '1人目：性別',                  'choice',       131,  0,  59, 'member1_gender'),
(60,  1, '2人目：フリガナ（姓 名）',     'text',         61,   0,  60, 'member2_furigana'),
(61,  1, '2人目：氏名（姓 名）',         'text',         62,   0,  61, 'member2_name'),
(62,  1, '2人目：生まれた日',            'date_western', 63,   0,  62, 'member2_dob'),
(63,  1, '2人目：世帯主との続柄',        'choice',       64,   0,  63, 'member2_relation'),
(64,  1, '2人目：性別',                  'choice',       132,  0,  64, 'member2_gender'),
-- ── 3名パス (Q65-Q79) ──
(65,  1, '1人目：フリガナ（姓 名）',     'text',         66,   0,  65, 'member1_furigana'),
(66,  1, '1人目：氏名（姓 名）',         'text',         67,   0,  66, 'member1_name'),
(67,  1, '1人目：生まれた日',            'date_western', 68,   0,  67, 'member1_dob'),
(68,  1, '1人目：世帯主との続柄',        'choice',       69,   0,  68, 'member1_relation'),
(69,  1, '1人目：性別',                  'choice',       133,  0,  69, 'member1_gender'),
(70,  1, '2人目：フリガナ（姓 名）',     'text',         71,   0,  70, 'member2_furigana'),
(71,  1, '2人目：氏名（姓 名）',         'text',         72,   0,  71, 'member2_name'),
(72,  1, '2人目：生まれた日',            'date_western', 73,   0,  72, 'member2_dob'),
(73,  1, '2人目：世帯主との続柄',        'choice',       74,   0,  73, 'member2_relation'),
(74,  1, '2人目：性別',                  'choice',       134,  0,  74, 'member2_gender'),
(75,  1, '3人目：フリガナ（姓 名）',     'text',         76,   0,  75, 'member3_furigana'),
(76,  1, '3人目：氏名（姓 名）',         'text',         77,   0,  76, 'member3_name'),
(77,  1, '3人目：生まれた日',            'date_western', 78,   0,  77, 'member3_dob'),
(78,  1, '3人目：世帯主との続柄',        'choice',       79,   0,  78, 'member3_relation'),
(79,  1, '3人目：性別',                  'choice',       135,  0,  79, 'member3_gender'),
-- ── 4名パス (Q80-Q99) ──
(80,  1, '1人目：フリガナ（姓 名）',     'text',         81,   0,  80, 'member1_furigana'),
(81,  1, '1人目：氏名（姓 名）',         'text',         82,   0,  81, 'member1_name'),
(82,  1, '1人目：生まれた日',            'date_western', 83,   0,  82, 'member1_dob'),
(83,  1, '1人目：世帯主との続柄',        'choice',       84,   0,  83, 'member1_relation'),
(84,  1, '1人目：性別',                  'choice',       136,  0,  84, 'member1_gender'),
(85,  1, '2人目：フリガナ（姓 名）',     'text',         86,   0,  85, 'member2_furigana'),
(86,  1, '2人目：氏名（姓 名）',         'text',         87,   0,  86, 'member2_name'),
(87,  1, '2人目：生まれた日',            'date_western', 88,   0,  87, 'member2_dob'),
(88,  1, '2人目：世帯主との続柄',        'choice',       89,   0,  88, 'member2_relation'),
(89,  1, '2人目：性別',                  'choice',       137,  0,  89, 'member2_gender'),
(90,  1, '3人目：フリガナ（姓 名）',     'text',         91,   0,  90, 'member3_furigana'),
(91,  1, '3人目：氏名（姓 名）',         'text',         92,   0,  91, 'member3_name'),
(92,  1, '3人目：生まれた日',            'date_western', 93,   0,  92, 'member3_dob'),
(93,  1, '3人目：世帯主との続柄',        'choice',       94,   0,  93, 'member3_relation'),
(94,  1, '3人目：性別',                  'choice',       138,  0,  94, 'member3_gender'),
(95,  1, '4人目：フリガナ（姓 名）',     'text',         96,   0,  95, 'member4_furigana'),
(96,  1, '4人目：氏名（姓 名）',         'text',         97,   0,  96, 'member4_name'),
(97,  1, '4人目：生まれた日',            'date_western', 98,   0,  97, 'member4_dob'),
(98,  1, '4人目：世帯主との続柄',        'choice',       99,   0,  98, 'member4_relation'),
(99,  1, '4人目：性別',                  'choice',       139,  0,  99, 'member4_gender'),
-- ── 5名パス (Q100-Q124) ──
(100, 1, '1人目：フリガナ（姓 名）',     'text',         101,  0, 100, 'member1_furigana'),
(101, 1, '1人目：氏名（姓 名）',         'text',         102,  0, 101, 'member1_name'),
(102, 1, '1人目：生まれた日',            'date_western', 103,  0, 102, 'member1_dob'),
(103, 1, '1人目：世帯主との続柄',        'choice',       104,  0, 103, 'member1_relation'),
(104, 1, '1人目：性別',                  'choice',       140,  0, 104, 'member1_gender'),
(105, 1, '2人目：フリガナ（姓 名）',     'text',         106,  0, 105, 'member2_furigana'),
(106, 1, '2人目：氏名（姓 名）',         'text',         107,  0, 106, 'member2_name'),
(107, 1, '2人目：生まれた日',            'date_western', 108,  0, 107, 'member2_dob'),
(108, 1, '2人目：世帯主との続柄',        'choice',       109,  0, 108, 'member2_relation'),
(109, 1, '2人目：性別',                  'choice',       141,  0, 109, 'member2_gender'),
(110, 1, '3人目：フリガナ（姓 名）',     'text',         111,  0, 110, 'member3_furigana'),
(111, 1, '3人目：氏名（姓 名）',         'text',         112,  0, 111, 'member3_name'),
(112, 1, '3人目：生まれた日',            'date_western', 113,  0, 112, 'member3_dob'),
(113, 1, '3人目：世帯主との続柄',        'choice',       114,  0, 113, 'member3_relation'),
(114, 1, '3人目：性別',                  'choice',       142,  0, 114, 'member3_gender'),
(115, 1, '4人目：フリガナ（姓 名）',     'text',         116,  0, 115, 'member4_furigana'),
(116, 1, '4人目：氏名（姓 名）',         'text',         117,  0, 116, 'member4_name'),
(117, 1, '4人目：生まれた日',            'date_western', 118,  0, 117, 'member4_dob'),
(118, 1, '4人目：世帯主との続柄',        'choice',       119,  0, 118, 'member4_relation'),
(119, 1, '4人目：性別',                  'choice',       143,  0, 119, 'member4_gender'),
(120, 1, '5人目：フリガナ（姓 名）',     'text',         121,  0, 120, 'member5_furigana'),
(121, 1, '5人目：氏名（姓 名）',         'text',         122,  0, 121, 'member5_name'),
(122, 1, '5人目：生まれた日',            'date_western', 123,  0, 122, 'member5_dob'),
(123, 1, '5人目：世帯主との続柄',        'choice',       124,  0, 123, 'member5_relation'),
(124, 1, '5人目：性別',                  'choice',       144,  0, 124, 'member5_gender');

-- 同時転出者: 続柄の選択肢
-- 続柄質問 ID: 53,54,58,59,63,64,68,69,73,74,78,79,83,84,88,89,93,94,98,99,103,104,108,109,113,114,118,119,123,124
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order)
SELECT q.qid, r.option_label, NULL, r.sort_order
FROM (
    SELECT 53 AS qid UNION ALL SELECT 58 UNION ALL SELECT 63 UNION ALL SELECT 68 UNION ALL
    SELECT 73 UNION ALL SELECT 78 UNION ALL SELECT 83 UNION ALL SELECT 88 UNION ALL
    SELECT 93 UNION ALL SELECT 98 UNION ALL SELECT 103 UNION ALL SELECT 108 UNION ALL
    SELECT 113 UNION ALL SELECT 118 UNION ALL SELECT 123
) q
JOIN (
    SELECT '世帯主' AS option_label,  1 AS sort_order UNION ALL
    SELECT '夫',             2 UNION ALL
    SELECT '妻',             3 UNION ALL
    SELECT '子',             4 UNION ALL
    SELECT '父',             5 UNION ALL
    SELECT '母',             6 UNION ALL
    SELECT '祖父',           7 UNION ALL
    SELECT '祖母',           8 UNION ALL
    SELECT '兄',             9 UNION ALL
    SELECT '弟',            10 UNION ALL
    SELECT '姉',            11 UNION ALL
    SELECT '妹',            12 UNION ALL
    SELECT '夫の父',        13 UNION ALL
    SELECT '妻の母',        14 UNION ALL
    SELECT '子の夫',        15 UNION ALL
    SELECT '子の妻',        16 UNION ALL
    SELECT '夫（未届）',     17 UNION ALL
    SELECT '妻（未届）',     18 UNION ALL
    SELECT 'その他',          19
) r;

-- 同時転出者: 性別の選択肢
-- 性別質問 ID: 54,59,64,69,74,79,84,89,94,99,104,109,114,119,124
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order)
SELECT q.qid, g.option_label, NULL, g.sort_order
FROM (
    SELECT 54 AS qid UNION ALL SELECT 59 UNION ALL SELECT 64 UNION ALL SELECT 69 UNION ALL
    SELECT 74 UNION ALL SELECT 79 UNION ALL SELECT 84 UNION ALL SELECT 89 UNION ALL
    SELECT 94 UNION ALL SELECT 99 UNION ALL SELECT 104 UNION ALL SELECT 109 UNION ALL
    SELECT 114 UNION ALL SELECT 119 UNION ALL SELECT 124
) q
JOIN (
    SELECT '男' AS option_label, 1 AS sort_order UNION ALL
    SELECT '女',                 2
) g;

-- ============================================================
-- 同時転出者: 外国籍ゲート（Q130-Q144）
-- 性別の次に「外国籍ですか？」を聞く
-- 日本国籍 → 次のメンバーへ（next_question_id）
-- 外国籍   → ①国籍（Q145-Q159）→ ③在留区分（Q260-Q274）→ ②カード（Q170-Q184）→…
-- ============================================================
INSERT INTO questions (id, procedure_id, question_text, question_type, next_question_id, question_situation, sort_order, pdf_field) VALUES
-- 1名パス
(130, 1, '1人目：外国籍ですか？', 'choice', NULL, 0, 130, NULL),
-- 2名パス
(131, 1, '1人目：外国籍ですか？', 'choice',   60, 0, 131, NULL),
(132, 1, '2人目：外国籍ですか？', 'choice', NULL, 0, 132, NULL),
-- 3名パス
(133, 1, '1人目：外国籍ですか？', 'choice',   70, 0, 133, NULL),
(134, 1, '2人目：外国籍ですか？', 'choice',   75, 0, 134, NULL),
(135, 1, '3人目：外国籍ですか？', 'choice', NULL, 0, 135, NULL),
-- 4名パス
(136, 1, '1人目：外国籍ですか？', 'choice',   85, 0, 136, NULL),
(137, 1, '2人目：外国籍ですか？', 'choice',   90, 0, 137, NULL),
(138, 1, '3人目：外国籍ですか？', 'choice',   95, 0, 138, NULL),
(139, 1, '4人目：外国籍ですか？', 'choice', NULL, 0, 139, NULL),
-- 5名パス
(140, 1, '1人目：外国籍ですか？', 'choice',  105, 0, 140, NULL),
(141, 1, '2人目：外国籍ですか？', 'choice',  110, 0, 141, NULL),
(142, 1, '3人目：外国籍ですか？', 'choice',  115, 0, 142, NULL),
(143, 1, '4人目：外国籍ですか？', 'choice',  120, 0, 143, NULL),
(144, 1, '5人目：外国籍ですか？', 'choice', NULL, 0, 144, NULL);

-- 外国籍ゲートの選択肢
-- 日本国籍 → questions.next_question_id に従う（NULL override）
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order)
SELECT q.qid, '日本国籍', NULL, 1
FROM (
    SELECT 130 AS qid UNION ALL SELECT 131 UNION ALL SELECT 132 UNION ALL SELECT 133 UNION ALL
    SELECT 134 UNION ALL SELECT 135 UNION ALL SELECT 136 UNION ALL SELECT 137 UNION ALL
    SELECT 138 UNION ALL SELECT 139 UNION ALL SELECT 140 UNION ALL SELECT 141 UNION ALL
    SELECT 142 UNION ALL SELECT 143 UNION ALL SELECT 144
) q;

-- 外国籍 → ①国籍（Q145-Q159）へ
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order)
SELECT m.gate_qid, '外国籍', m.nat_qid, 2
FROM (
    SELECT 130 AS gate_qid, 145 AS nat_qid UNION ALL
    SELECT 131, 146 UNION ALL
    SELECT 132, 147 UNION ALL
    SELECT 133, 148 UNION ALL
    SELECT 134, 149 UNION ALL
    SELECT 135, 150 UNION ALL
    SELECT 136, 151 UNION ALL
    SELECT 137, 152 UNION ALL
    SELECT 138, 153 UNION ALL
    SELECT 139, 154 UNION ALL
    SELECT 140, 155 UNION ALL
    SELECT 141, 156 UNION ALL
    SELECT 142, 157 UNION ALL
    SELECT 143, 158 UNION ALL
    SELECT 144, 159
) m;

-- ① 国籍・地域 質問（Q145-Q159）→ 次は③在留区分タイプ（Q260-Q274）
INSERT INTO questions (id, procedure_id, question_text, question_type, next_question_id, question_situation, sort_order, pdf_field) VALUES
-- 1名パス
(145, 1, '1人目：国籍・地域',   'text', 260, 0, 145, 'member1_nationality'),
-- 2名パス
(146, 1, '1人目：国籍・地域',   'text', 261, 0, 146, 'member1_nationality'),
(147, 1, '2人目：国籍・地域',   'text', 262, 0, 147, 'member2_nationality'),
-- 3名パス
(148, 1, '1人目：国籍・地域',   'text', 263, 0, 148, 'member1_nationality'),
(149, 1, '2人目：国籍・地域',   'text', 264, 0, 149, 'member2_nationality'),
(150, 1, '3人目：国籍・地域',   'text', 265, 0, 150, 'member3_nationality'),
-- 4名パス
(151, 1, '1人目：国籍・地域',   'text', 266, 0, 151, 'member1_nationality'),
(152, 1, '2人目：国籍・地域',   'text', 267, 0, 152, 'member2_nationality'),
(153, 1, '3人目：国籍・地域',   'text', 268, 0, 153, 'member3_nationality'),
(154, 1, '4人目：国籍・地域',   'text', 269, 0, 154, 'member4_nationality'),
-- 5名パス
(155, 1, '1人目：国籍・地域',   'text', 270, 0, 155, 'member1_nationality'),
(156, 1, '2人目：国籍・地域',   'text', 271, 0, 156, 'member2_nationality'),
(157, 1, '3人目：国籍・地域',   'text', 272, 0, 157, 'member3_nationality'),
(158, 1, '4人目：国籍・地域',   'text', 273, 0, 158, 'member4_nationality'),
(159, 1, '5人目：国籍・地域',   'text', 274, 0, 159, 'member5_nationality');

-- ============================================================
-- 外国籍メンバー追加情報: ②在留カード(Q170-184) ④在留資格(Q185-199)
--                        ⑤在留期間(Q200-214) ⑥満了日(Q215-229)
-- ============================================================

-- ② 在留カード番号（Q170-Q184）→ ④在留資格（Q185-Q199）へ
INSERT INTO questions (id, procedure_id, question_text, question_type, next_question_id, question_situation, sort_order, pdf_field) VALUES
-- 1名パス
(170, 1, '1人目：在留カード番号',   'text', 185, 0, 170, 'member1_card_number'),
-- 2名パス
(171, 1, '1人目：在留カード番号',   'text', 186, 0, 171, 'member1_card_number'),
(172, 1, '2人目：在留カード番号',   'text', 187, 0, 172, 'member2_card_number'),
-- 3名パス
(173, 1, '1人目：在留カード番号',   'text', 188, 0, 173, 'member1_card_number'),
(174, 1, '2人目：在留カード番号',   'text', 189, 0, 174, 'member2_card_number'),
(175, 1, '3人目：在留カード番号',   'text', 190, 0, 175, 'member3_card_number'),
-- 4名パス
(176, 1, '1人目：在留カード番号',   'text', 191, 0, 176, 'member1_card_number'),
(177, 1, '2人目：在留カード番号',   'text', 192, 0, 177, 'member2_card_number'),
(178, 1, '3人目：在留カード番号',   'text', 193, 0, 178, 'member3_card_number'),
(179, 1, '4人目：在留カード番号',   'text', 194, 0, 179, 'member4_card_number'),
-- 5名パス
(180, 1, '1人目：在留カード番号',   'text', 195, 0, 180, 'member1_card_number'),
(181, 1, '2人目：在留カード番号',   'text', 196, 0, 181, 'member2_card_number'),
(182, 1, '3人目：在留カード番号',   'text', 197, 0, 182, 'member3_card_number'),
(183, 1, '4人目：在留カード番号',   'text', 198, 0, 183, 'member4_card_number'),
(184, 1, '5人目：在留カード番号',   'text', 199, 0, 184, 'member5_card_number');

-- ④ 在留資格（Q185-Q199）→ 永住者はスキップ / それ以外は⑤在留期間へ
-- next_question_id=NULL: 選択肢のoverrideで行き先を制御
INSERT INTO questions (id, procedure_id, question_text, question_type, next_question_id, question_situation, sort_order, pdf_field) VALUES
-- 1名パス
(185, 1, '1人目：在留資格',   'choice', NULL, 0, 185, 'member1_residence_status'),
-- 2名パス
(186, 1, '1人目：在留資格',   'choice', NULL, 0, 186, 'member1_residence_status'),
(187, 1, '2人目：在留資格',   'choice', NULL, 0, 187, 'member2_residence_status'),
-- 3名パス
(188, 1, '1人目：在留資格',   'choice', NULL, 0, 188, 'member1_residence_status'),
(189, 1, '2人目：在留資格',   'choice', NULL, 0, 189, 'member2_residence_status'),
(190, 1, '3人目：在留資格',   'choice', NULL, 0, 190, 'member3_residence_status'),
-- 4名パス
(191, 1, '1人目：在留資格',   'choice', NULL, 0, 191, 'member1_residence_status'),
(192, 1, '2人目：在留資格',   'choice', NULL, 0, 192, 'member2_residence_status'),
(193, 1, '3人目：在留資格',   'choice', NULL, 0, 193, 'member3_residence_status'),
(194, 1, '4人目：在留資格',   'choice', NULL, 0, 194, 'member4_residence_status'),
-- 5名パス
(195, 1, '1人目：在留資格',   'choice', NULL, 0, 195, 'member1_residence_status'),
(196, 1, '2人目：在留資格',   'choice', NULL, 0, 196, 'member2_residence_status'),
(197, 1, '3人目：在留資格',   'choice', NULL, 0, 197, 'member3_residence_status'),
(198, 1, '4人目：在留資格',   'choice', NULL, 0, 198, 'member4_residence_status'),
(199, 1, '5人目：在留資格',   'choice', NULL, 0, 199, 'member5_residence_status');

-- Q185-Q199 の非永住者選択肢（override = 対応する⑤在留期間質問）
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order)
SELECT m.qid, r.option_label, m.period_qid, r.sort_order
FROM (
    SELECT 185 AS qid, 200 AS period_qid UNION ALL
    SELECT 186, 201 UNION ALL
    SELECT 187, 202 UNION ALL
    SELECT 188, 203 UNION ALL
    SELECT 189, 204 UNION ALL
    SELECT 190, 205 UNION ALL
    SELECT 191, 206 UNION ALL
    SELECT 192, 207 UNION ALL
    SELECT 193, 208 UNION ALL
    SELECT 194, 209 UNION ALL
    SELECT 195, 210 UNION ALL
    SELECT 196, 211 UNION ALL
    SELECT 197, 212 UNION ALL
    SELECT 198, 213 UNION ALL
    SELECT 199, 214
) m
JOIN (
    SELECT '日本人の配偶者等'         AS option_label,  1 AS sort_order UNION ALL
    SELECT '永住者の配偶者等',                           2 UNION ALL
    SELECT '定住者',                                     3 UNION ALL
    SELECT '技術・人文知識・国際業務',                    4 UNION ALL
    SELECT '特定技能',                                    5 UNION ALL
    SELECT '技能実習',                                    6 UNION ALL
    SELECT '留学',                                        7 UNION ALL
    SELECT '家族滞在',                                    8 UNION ALL
    SELECT '高度専門職',                                  9 UNION ALL
    SELECT '経営・管理',                                 10 UNION ALL
    SELECT 'その他',                                     11
) r;

-- Q185-Q199 の永住者・特別永住者選択肢（⑤⑥をスキップ → 次のメンバー先頭または終了）
-- NULL override → questions.next_question_id=NULL → 終了
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order) VALUES
(185, '永住者',     NULL, 12),
(186, '永住者',       60, 12),
(187, '永住者',     NULL, 12),
(188, '永住者',       70, 12),
(189, '永住者',       75, 12),
(190, '永住者',     NULL, 12),
(191, '永住者',       85, 12),
(192, '永住者',       90, 12),
(193, '永住者',       95, 12),
(194, '永住者',     NULL, 12),
(195, '永住者',     105, 12),
(196, '永住者',     110, 12),
(197, '永住者',     115, 12),
(198, '永住者',     120, 12),
(199, '永住者',     NULL, 12),
-- 特別永住者も在留期間・満了日なし → 同様にスキップ
(185, '特別永住者', NULL, 13),
(186, '特別永住者',   60, 13),
(187, '特別永住者', NULL, 13),
(188, '特別永住者',   70, 13),
(189, '特別永住者',   75, 13),
(190, '特別永住者', NULL, 13),
(191, '特別永住者',   85, 13),
(192, '特別永住者',   90, 13),
(193, '特別永住者',   95, 13),
(194, '特別永住者', NULL, 13),
(195, '特別永住者', 105, 13),
(196, '特別永住者', 110, 13),
(197, '特別永住者', 115, 13),
(198, '特別永住者', 120, 13),
(199, '特別永住者', NULL, 13);

-- ⑤ 在留期間（Q200-Q214）→ ⑥満了日（Q215-Q229）へ
INSERT INTO questions (id, procedure_id, question_text, question_type, next_question_id, question_situation, sort_order, pdf_field) VALUES
-- 1名パス
(200, 1, '1人目：在留期間',   'choice', 215, 0, 200, 'member1_residence_period'),
-- 2名パス
(201, 1, '1人目：在留期間',   'choice', 216, 0, 201, 'member1_residence_period'),
(202, 1, '2人目：在留期間',   'choice', 217, 0, 202, 'member2_residence_period'),
-- 3名パス
(203, 1, '1人目：在留期間',   'choice', 218, 0, 203, 'member1_residence_period'),
(204, 1, '2人目：在留期間',   'choice', 219, 0, 204, 'member2_residence_period'),
(205, 1, '3人目：在留期間',   'choice', 220, 0, 205, 'member3_residence_period'),
-- 4名パス
(206, 1, '1人目：在留期間',   'choice', 221, 0, 206, 'member1_residence_period'),
(207, 1, '2人目：在留期間',   'choice', 222, 0, 207, 'member2_residence_period'),
(208, 1, '3人目：在留期間',   'choice', 223, 0, 208, 'member3_residence_period'),
(209, 1, '4人目：在留期間',   'choice', 224, 0, 209, 'member4_residence_period'),
-- 5名パス
(210, 1, '1人目：在留期間',   'choice', 225, 0, 210, 'member1_residence_period'),
(211, 1, '2人目：在留期間',   'choice', 226, 0, 211, 'member2_residence_period'),
(212, 1, '3人目：在留期間',   'choice', 227, 0, 212, 'member3_residence_period'),
(213, 1, '4人目：在留期間',   'choice', 228, 0, 213, 'member4_residence_period'),
(214, 1, '5人目：在留期間',   'choice', 229, 0, 214, 'member5_residence_period');

-- Q200-Q214 の在留期間選択肢
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order)
SELECT q.qid, r.option_label, NULL, r.sort_order
FROM (
    SELECT 200 AS qid UNION ALL SELECT 201 UNION ALL SELECT 202 UNION ALL SELECT 203 UNION ALL
    SELECT 204 UNION ALL SELECT 205 UNION ALL SELECT 206 UNION ALL SELECT 207 UNION ALL
    SELECT 208 UNION ALL SELECT 209 UNION ALL SELECT 210 UNION ALL SELECT 211 UNION ALL
    SELECT 212 UNION ALL SELECT 213 UNION ALL SELECT 214
) q
JOIN (
    SELECT '5年'   AS option_label, 1 AS sort_order UNION ALL
    SELECT '3年',                   2 UNION ALL
    SELECT '1年',                   3 UNION ALL
    SELECT '6か月',                 4 UNION ALL
    SELECT '4か月',                 5 UNION ALL
    SELECT '3か月',                 6 UNION ALL
    SELECT '30日',                  7 UNION ALL
    SELECT '15日',                  8
) r;

-- ⑥ 在留期間の満了日（Q215-Q229）→ 次は次のメンバーの先頭（またはNULL）
INSERT INTO questions (id, procedure_id, question_text, question_type, next_question_id, question_situation, sort_order, pdf_field) VALUES
-- 1名パス
(215, 1, '1人目：在留期間の満了日',  'date_western', NULL, 0, 215, 'member1_residence_expiry'),
-- 2名パス
(216, 1, '1人目：在留期間の満了日',  'date_western',  60, 0, 216, 'member1_residence_expiry'),
(217, 1, '2人目：在留期間の満了日',  'date_western', NULL, 0, 217, 'member2_residence_expiry'),
-- 3名パス
(218, 1, '1人目：在留期間の満了日',  'date_western',  70, 0, 218, 'member1_residence_expiry'),
(219, 1, '2人目：在留期間の満了日',  'date_western',  75, 0, 219, 'member2_residence_expiry'),
(220, 1, '3人目：在留期間の満了日',  'date_western', NULL, 0, 220, 'member3_residence_expiry'),
-- 4名パス
(221, 1, '1人目：在留期間の満了日',  'date_western',  85, 0, 221, 'member1_residence_expiry'),
(222, 1, '2人目：在留期間の満了日',  'date_western',  90, 0, 222, 'member2_residence_expiry'),
(223, 1, '3人目：在留期間の満了日',  'date_western',  95, 0, 223, 'member3_residence_expiry'),
(224, 1, '4人目：在留期間の満了日',  'date_western', NULL, 0, 224, 'member4_residence_expiry'),
-- 5名パス
(225, 1, '1人目：在留期間の満了日',  'date_western', 105, 0, 225, 'member1_residence_expiry'),
(226, 1, '2人目：在留期間の満了日',  'date_western', 110, 0, 226, 'member2_residence_expiry'),
(227, 1, '3人目：在留期間の満了日',  'date_western', 115, 0, 227, 'member3_residence_expiry'),
(228, 1, '4人目：在留期間の満了日',  'date_western', 120, 0, 228, 'member4_residence_expiry'),
(229, 1, '5人目：在留期間の満了日',  'date_western', NULL, 0, 229, 'member5_residence_expiry');

-- ============================================================
-- 同居（方書き）質問 Q160-Q163
-- ============================================================
INSERT INTO questions (id, procedure_id, question_text, question_type, next_question_id, question_situation, sort_order, pdf_field) VALUES
(160, 1, '引越し先は、どなたかの家に同居（居候）しますか？',       'choice', 5, 0, 160, NULL),
(162, 1, '同居先の世帯主の苗字（またはフルネーム）を入力してください', 'text',   5, 0, 162, 'new_address_kata'),
(161, 1, '元の住所では、どなたかの家に同居（居候）していましたか？', 'choice', 8, 0, 161, NULL),
(163, 1, '同居先の世帯主の苗字（またはフルネーム）を入力してください', 'text',   8, 0, 163, 'old_address_kata');

-- 同居質問の選択肢
INSERT INTO question_options (question_id, option_label, override_next_question_id, sort_order) VALUES
(160, 'はい', 162, 1),
(160, 'いいえ', 5,  2),
(161, 'はい', 163, 1),
(161, 'いいえ', 8,  2);