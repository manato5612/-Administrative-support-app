"""
PDF 記入ユーティリティ（転出届）
座標は sample.py を参照
"""
import io
import os

import pymupdf

FONT_PATH = "C:/Windows/Fonts/msgothic.ttc"
FONT_NAME = "ms-gothic"
BLACK = (0, 0, 0)

# ─────────────────────────────────────────────
# 内部ヘルパー
# ─────────────────────────────────────────────

def _write(page, x, y, text, size=10, color=BLACK):
    """ページに1テキストを描画"""
    page.insert_text(
        (x, y), str(text),
        fontname=FONT_NAME,
        fontfile=FONT_PATH,
        fontsize=size,
        color=color,
    )


def _split_date(value: str):
    """
    "YYYY-MM-DD" or "YYYYMMDD" → (year_str, month_str, day_str)
    値が空/不正なら ("", "", "") を返す
    """
    v = (value or "").replace("/", "-").replace(".", "-")
    parts = v.split("-")
    if len(parts) == 3:
        return parts[0], parts[1], parts[2]
    if len(v) == 8 and v.isdigit():
        return v[0:4], v[4:6], v[6:8]
    return v, "", ""


def _to_reiwa_year(year_str: str) -> str:
    """西暦年文字列 → 令和年文字列（2019→1, 2024→6 など）"""
    try:
        y = int(year_str)
        if y >= 2019:
            return str(y - 2018)
    except (ValueError, TypeError):
        pass
    return year_str


def _split_postal(value: str):
    """
    "123-4567" or "1234567" → (upper3, lower4)
    """
    v = (value or "").replace("-", "").replace(" ", "")
    if len(v) >= 7:
        return v[:3], v[3:7]
    return v, ""


def _split_name(value: str):
    """
    "山田 太郎" → ("山田", "太郎")  スペースで分割、なければ全体を苗字とする
    """
    parts = (value or "").split()
    if len(parts) >= 2:
        return parts[0], " ".join(parts[1:])
    return (value or ""), ""


def _split_phone(value: str):
    """
    "090-1234-5678" → ("090", "1234", "5678")
    """
    v = (value or "").replace(" ", "")
    parts = v.split("-")
    if len(parts) == 3:
        return parts[0], parts[1], parts[2]
    # 数字だけのパターン (11桁)
    if v.isdigit() and len(v) == 11:
        return v[0:3], v[3:7], v[7:11]
    return v, "", ""


# ─────────────────────────────────────────────
# 座標ルックアップ（sample.py の match 文を関数化）
# ─────────────────────────────────────────────

def _x_for_address(length: int):
    """住所・本籍(文字数→x座標, フォントサイズ)"""
    if length <= 10:
        return 200, 13
    elif length <= 12:
        return 196, 13
    elif length <= 14:
        return 181, 13
    elif length <= 16:
        return 170, 13
    elif length <= 18:
        return 165, 13
    elif length <= 20:
        return 140, 13
    elif length <= 22:
        return 125, 13
    elif length <= 24:
        return 115, 13
    elif length <= 26:
        return 100, 11
    elif length <= 28:
        return 85, 11
    else:
        return 60, 11


def _x_for_head_last(length: int):
    """世帯主・苗字 (x, size)"""
    if length == 1:
        return 520, 12
    elif length == 2:
        return 505, 12
    elif length == 3:
        return 495, 12
    elif length == 4:
        return 480, 12
    else:
        return 473, 12


def _x_for_head_first(length: int):
    """世帯主・名前 (固定x＋size)"""
    if length == 1:
        return 538, 12
    elif length == 2:
        return 539, 12
    elif length == 3:
        return 540, 12
    else:
        return 541, 12


def _x_for_筆頭者_last(length: int):
    if length == 1:
        return 458, 11
    elif length == 2:
        return 448, 11
    elif length == 3:
        return 438, 11
    elif length == 4:
        return 424, 11
    else:
        return 412, 11


def _x_for_筆頭者_first(length: int):
    if length == 1:
        return 474, 11
    elif length == 2:
        return 478, 11
    else:
        return 480, 11


def _x_for_reporter_last(length: int):
    if length == 1:
        return 665, 11
    elif length == 2:
        return 663, 11
    elif length == 3:
        return 662, 11
    elif length == 4:
        return 661, 11
    else:
        return 660, 11


def _x_for_方書(length: int):
    if length == 1:
        return 393, 9
    elif length == 2:
        return 392, 9
    elif length == 3:
        return 390, 9
    elif length == 4:
        return 393, 9
    else:
        return 380, 9


# ─────────────────────────────────────────────
# 家族メンバー行 座標（sample.py より）
# ─────────────────────────────────────────────
_MEMBER_ROW_Y = {
    1: {'furigana': 295, 'name': 320, 'dob': 305, 'relation': 325, 'gender': 325, 'legal_status': 327, 'nationality': 295, 'card': 312, 'res_status': 295, 'period': 312, 'expiry': 328},
    2: {'furigana': 345, 'name': 370, 'dob': 355, 'relation': 375, 'gender': 375, 'legal_status': 375, 'nationality': 345, 'card': 361, 'res_status': 344, 'period': 360, 'expiry': 376},
    3: {'furigana': 393, 'name': 418, 'dob': 403, 'relation': 425, 'gender': 425, 'legal_status': 424, 'nationality': 393, 'card': 410, 'res_status': 392, 'period': 409, 'expiry': 425},
    4: {'furigana': 442, 'name': 466, 'dob': 453, 'relation': 475, 'gender': 475, 'legal_status': 472, 'nationality': 442, 'card': 458, 'res_status': 442, 'period': 457, 'expiry': 473},
    5: {'furigana': 491, 'name': 516, 'dob': 501, 'relation': 520, 'gender': 520, 'legal_status': 520, 'nationality': 491, 'card': 506, 'res_status': 490, 'period': 505, 'expiry': 521},
}


def _x_for_member_name_last(length: int):
    """家族 氏名 苗字 (x, size)"""
    if length == 1:  return 140, 13
    elif length == 2: return 128, 13
    elif length == 3: return 112, 13
    elif length == 4: return 100, 13
    else:             return  88, 13


def _x_for_member_name_first(length: int):
    """家族 氏名 名前 (x, size)"""
    if length == 1:       return 158, 13
    elif length in (2, 5): return 160, 13
    elif length == 3:     return 162, 13
    else:                 return 161, 13


def _x_for_furigana_last(length: int):
    """フリガナ 苗字 (x, size)"""
    if length <= 2: return 112, 9
    elif length == 3: return 108, 9
    elif length == 4: return  98, 9
    elif length == 5: return  96, 9
    elif length == 6: return  92, 9
    elif length == 7: return  84, 9
    else:             return  78, 9


def _x_for_furigana_first(length: int):
    """フリガナ 名前 (x, size)"""
    if length <= 2: return 178, 9
    elif length == 3: return 174, 9
    elif length == 4: return 170, 9
    elif length == 5: return 168, 9
    elif length == 6: return 165, 9
    else:             return 166, 9


def _x_for_nationality(length: int):
    """国籍・地域 (x, size)"""
    if length <= 2:   return 405, 12
    elif length == 3: return 400, 13
    elif length == 4: return 396, 13
    elif length == 5: return 392, 13
    elif length == 6: return 386, 13
    elif length == 7: return 384, 11
    elif length == 8: return 382, 10
    elif length == 9: return 380, 9
    elif length == 10: return 379, 8
    elif length <= 12: return 378, 7
    elif length <= 15: return 378, 6
    else:              return 378, 5


def _x_for_residence_status(length: int):
    """同時転出者 ④在留資格 (x, size)  sample.py の match 文より"""
    if length <= 2:    return 505, 12
    elif length == 3:  return 495, 13
    elif length == 4:  return 489, 13
    elif length == 5:  return 485, 13
    elif length == 6:  return 479, 13
    elif length == 7:  return 479, 11
    elif length == 8:  return 477, 10
    elif length == 9:  return 477, 9
    elif length == 10: return 477, 8
    elif length <= 12: return 477, 7
    elif length <= 15: return 477, 6
    else:              return 477, 5


def _x_for_relation(length: int):
    """続柄 (x, size)"""
    if length == 1:  return 289, 14
    elif length == 2: return 283, 14
    elif length == 3: return 278, 14
    elif length == 4: return 272, 12
    else:            return 270, 10


# ─────────────────────────────────────────────
# フィールド別描画
# ─────────────────────────────────────────────

def _write_date_field(page, value, x_y: str, year_pos, month_pos, day_pos, size=10, wareki=False):
    y_str, m_str, d_str = _split_date(value)
    if wareki and y_str:
        y_str = _to_reiwa_year(y_str)
    if y_str:
        _write(page, year_pos[0],  year_pos[1],  y_str, size)
    if m_str:
        _write(page, month_pos[0], month_pos[1], m_str, size)
    if d_str:
        _write(page, day_pos[0],   day_pos[1],   d_str, size)


def _write_postal(page, value, upper_pos, lower_pos):
    u3, l4 = _split_postal(value)
    if u3:
        _write(page, upper_pos[0], upper_pos[1], u3, 9)
    if l4:
        _write(page, lower_pos[0], lower_pos[1], l4, 9)


def _write_address(page, value, y):
    text = (value or "").strip()
    if not text:
        return
    x, size = _x_for_address(len(text))
    _write(page, x, y, text, size)


def _write_head_name(page, value, y):
    last, first = _split_name(value)
    if last:
        x, s = _x_for_head_last(len(last))
        _write(page, x, y, last, s)
    if first:
        x, s = _x_for_head_first(len(first))
        _write(page, x, y, first, s)


def _write_筆頭者(page, value, y):
    last, first = _split_name(value)
    if last:
        x, s = _x_for_筆頭者_last(len(last))
        _write(page, x, y, last, s)
    if first:
        x, s = _x_for_筆頭者_first(len(first))
        _write(page, x, y, first, s)


def _write_reporter(page, value, y):
    last, first = _split_name(value)
    if last:
        x, s = _x_for_reporter_last(len(last))
        _write(page, x, y, last, s)
    if first:
        # 名前は固定 x=720
        _write(page, 720, y, first, 11)


def _write_phone(page, value):
    p1, p2, p3 = _split_phone(value)
    if p1:
        _write(page, 636, 192, p1, 9)
    if p2:
        _write(page, 685, 192, p2, 9)
    if p3:
        _write(page, 736, 192, p3, 9)


def _write_member_row(page, n: int, answers: dict):
    """同時転出者N人目（1-4）の家族行をPDFに書き込む。行1=本人のための+1シフトで行2-5に書く。"""
    y = _MEMBER_ROW_Y.get(n + 1)  # 行1は本人用、同時転出者は行2から
    if not y:
        return

    # フリガナ
    furigana = (answers.get(f'member{n}_furigana') or '').strip()
    if furigana:
        last, first = _split_name(furigana)
        if last:
            x, s = _x_for_furigana_last(len(last))
            _write(page, x, y['furigana'], last, s)
        if first:
            x, s = _x_for_furigana_first(len(first))
            _write(page, x, y['furigana'], first, s)

    # 氏名
    name = (answers.get(f'member{n}_name') or '').strip()
    if name:
        last, first = _split_name(name)
        if last:
            x, s = _x_for_member_name_last(len(last))
            _write(page, x, y['name'], last, s)
        if first:
            x, s = _x_for_member_name_first(len(first))
            _write(page, x, y['name'], first, s)

    # 生まれた日（西暦のまま書き込む）
    dob = (answers.get(f'member{n}_dob') or '').strip()
    if dob:
        yy, mm, dd = _split_date(dob)
        if yy:
            _write(page, 265, y['dob'], yy, 12)
        if mm:
            _write(page, 312, y['dob'], mm, 12)
        if dd:
            _write(page, 342, y['dob'], dd, 12)

    # 続柄
    relation = (answers.get(f'member{n}_relation') or '').strip()
    if relation:
        x, s = _x_for_relation(len(relation))
        _write(page, x, y['relation'], relation, s)

    # 性別（男 or 女）
    gender = (answers.get(f'member{n}_gender') or '').strip()
    if gender:
        _write(page, 345, y['gender'], gender, 12)

    # ③ 法30条の45の区分チェックボックス（外国籍のみ）
    legal_status = (answers.get(f'member{n}_legal_status') or '').strip()
    if legal_status == '特別永住者':
        _write(page, 379, y['legal_status'], '✓', 12)
    elif legal_status == '中長期在留者':
        _write(page, 408, y['legal_status'], '✓', 12)

    # ① 国籍・地域（外国籍の場合のみ）
    nationality = (answers.get(f'member{n}_nationality') or '').strip()
    if nationality:
        x, s = _x_for_nationality(len(nationality))
        _write(page, x, y['nationality'], nationality, s)

    # ② 在留カード番号（外国籍の場合のみ）
    card = (answers.get(f'member{n}_card_number') or '').strip()
    if card:
        _write(page, 394, y['card'], card, 12)

    # ④ 在留資格（外国籍の場合のみ）
    res_status = (answers.get(f'member{n}_residence_status') or '').strip()
    if res_status:
        x, s = _x_for_residence_status(len(res_status))
        _write(page, x, y['res_status'], res_status, s)

    # ⑤ 在留期間（外国籍の場合のみ、和暦）
    res_period = (answers.get(f'member{n}_residence_period') or '').strip()
    if res_period:
        _write_date_field(
            page, res_period, f'member{n}_period',
            (480, y['period']), (518, y['period']), (547, y['period']),
            wareki=True,
        )

    # ⑥ 在留期間の満了日（外国籍の場合のみ、和暦）
    res_expiry = (answers.get(f'member{n}_residence_expiry') or '').strip()
    if res_expiry:
        _write_date_field(
            page, res_expiry, f'member{n}_expiry',
            (480, y['expiry']), (518, y['expiry']), (547, y['expiry']),
            wareki=True,
        )


# ─────────────────────────────────────────────
# メイン: PDF 記入
# ─────────────────────────────────────────────



def _write_applicant_row(page, answers: dict):
    """届出者本人の情報を行1（_MEMBER_ROW_Y[1]）に書き込む"""
    y = _MEMBER_ROW_Y[1]

    def av(key):
        return (answers.get(key) or '').strip()

    # フリガナ
    furigana = av('applicant_furigana')
    if furigana:
        last, first = _split_name(furigana)
        if last:
            x, s = _x_for_furigana_last(len(last))
            _write(page, x, y['furigana'], last, s)
        if first:
            x, s = _x_for_furigana_first(len(first))
            _write(page, x, y['furigana'], first, s)

    # 氏名
    name = av('applicant_name')
    if name:
        last, first = _split_name(name)
        if last:
            x, s = _x_for_member_name_last(len(last))
            _write(page, x, y['name'], last, s)
        if first:
            x, s = _x_for_member_name_first(len(first))
            _write(page, x, y['name'], first, s)

    # 生年月日
    dob = av('applicant_dob')
    if dob:
        yy, mm, dd = _split_date(dob)
        if yy: _write(page, 265, y['dob'], yy, 12)
        if mm: _write(page, 312, y['dob'], mm, 12)
        if dd: _write(page, 342, y['dob'], dd, 12)

    # 続柄（本人固定）
    x, s = _x_for_relation(2)
    _write(page, x, y['relation'], '本人', s)

    # 性別
    gender = av('applicant_gender')
    if gender:
        _write(page, 345, y['gender'], gender, 12)

    # ③ 法30条の45の区分 チェックボックス
    legal_status = av('applicant_legal_status')
    if legal_status == '特別永住者':
        _write(page, 379, y['legal_status'], '✓', 12)
    elif legal_status == '中長期在留者':
        _write(page, 408, y['legal_status'], '✓', 12)

    # ① 国籍・地域（外国籍の場合）
    nationality = av('applicant_nationality')
    if nationality:
        x, s = _x_for_nationality(len(nationality))
        _write(page, x, y['nationality'], nationality, s)

    # ② 在留カード番号（Q20 pdf_field='residence_card_number'）
    card = av('residence_card_number')
    if card:
        _write(page, 394, y['card'], card, 12)

    # ④ 在留資格（Q21/Q25 pdf_field='residence_status'）
    res_status = av('residence_status')
    if res_status:
        x, s = _x_for_residence_status(len(res_status))
        _write(page, x, y['res_status'], res_status, s)

    # ⑤ 在留期間（Q22 pdf_field='residence_period'）
    res_period = av('residence_period')
    if res_period:
        _write_date_field(
            page, res_period, 'applicant_period',
            (480, y['period']), (518, y['period']), (547, y['period']),
            wareki=True,
        )

    # ⑥ 在留期間の満了日（Q23 pdf_field='residence_expiry_date'）
    res_expiry = av('residence_expiry_date')
    if res_expiry:
        _write_date_field(
            page, res_expiry, 'applicant_expiry',
            (480, y['expiry']), (518, y['expiry']), (547, y['expiry']),
            wareki=True,
        )

def fill_moving_pdf(answers: dict, template_path: str) -> bytes:
    """
    answers: { pdf_field名: 回答文字列, ... }
    template_path: 元PDF のパス
    戻り値: 記入済みPDF の bytes
    """
    doc = pymupdf.open(template_path)
    page = doc[0]

    def ans(key):
        return (answers.get(key) or "").strip()

    # ── 届出年月日 ──────────────────────────────
    _write_date_field(
        page, ans("report_date"), "届出",
        (91, 87), (125, 87), (158, 87),
        wareki=True,
    )

    # ── 異動（引越し）年月日 ─────────────────────
    _write_date_field(
        page, ans("transfer_date"), "異動",
        (240, 87), (273, 87), (307, 87),
        wareki=True,
    )

    # ── 新住所 郵便番号 ──────────────────────────
    _write_postal(page, ans("new_postal_code"), (145, 106), (175, 106))

    # ── 新住所（）方 ─────────────────────────────
    new_kata = ans("new_address_kata")
    if new_kata:
        x, s = _x_for_方書(len(new_kata))
        _write(page, x, 105, new_kata, s)

    # ── 新住所 住所 ──────────────────────────────
    _write_address(page, ans("new_address"), 129)

    # ── 新住所 世帯主氏名 ────────────────────────
    _write_head_name(page, ans("new_head_name"), 127)

    # ── 現住所（旧住所）郵便番号 ──────────────────
    _write_postal(page, ans("old_postal_code"), (145, 160), (175, 160))

    # ── 旧住所（）方 ─────────────────────────────
    old_kata = ans("old_address_kata")
    if old_kata:
        x, s = _x_for_方書(len(old_kata))
        _write(page, x, 160, old_kata, s)

    # ── 現住所 住所 ──────────────────────────────
    _write_address(page, ans("old_address"), 189)

    # ── 現住所 世帯主氏名 ────────────────────────
    _write_head_name(page, ans("old_head_name"), 184)

    # ── 本籍地（日本国籍のみ）───────────────────
    domicile = ans("domicile")
    if domicile:
        x, size = _x_for_address(len(domicile))
        _write(page, x, 232, domicile, size)

    # ── 筆頭者氏名 ───────────────────────────────
    _write_筆頭者(page, ans("head_name"), 232)

    # ── 届出人氏名 ───────────────────────────────
    _write_reporter(page, ans("reporter_name"), 132)

    # ── 昼間の連絡先 ─────────────────────────────
    _write_phone(page, ans("contact_phone"))

    # ── 届人チェックボックス（本人） ──────────────
    # reporter_name が入力されていれば「本人」にチェック
    if ans("reporter_name"):
        _write(page, 617, 125, "✓", 9)
    # ── 行1: 本人（届出者）────────────────────────
    _write_applicant_row(page, answers)
    # ── 行2-5: 同時転出者（1-4名）────────────────
    for n in range(1, 5):
        _write_member_row(page, n, answers)
    buf = io.BytesIO()
    doc.save(buf)
    doc.close()
    return buf.getvalue()
