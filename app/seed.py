import os
from app import db, create_app
from app.models import Procedure, Question, QuestionOption

def seed_data(app=None):
    if app is None:
        app = create_app()

    with app.app_context():
        print("[seed] データ投入を開始します...")

        # --- 1. 手続き (Procedures) ---
        procedures_list = [
            (1, '妊娠届', '妊娠した際に提出する届出（母子手帳の交付など）'),
            (2, '出生届', '子どもが生まれた際に提出する届出'),
            (3, '児童手当申請', '児童手当の新規申請'),
            (4, '保育園入園申請', '保育園への入園を申請する手続き'),
            (5, '小学校入学手続き', '小学校入学に関する手続き'),
            (6, '婚姻届', '婚姻の届出'),
            (7, '離婚届', '離婚の届出'),
            (8, '転出届', '他の市区町村または海外へ引越しする際に提出する届出'),
            (9, '転入届', '他の市区町村から引越してきた際に提出する届出'),
            (10, '転居届', '同一市区町村内での引越しの届出'),
            (11, '国民健康保険加入', '退職後などに国民健康保険へ加入する手続き'),
            (12, '国民年金加入', '退職後などに国民年金第1号被保険者になる手続き'),
            (13, '雇用保険申請', '失業給付の申請手続き'),
            (14, '死亡届', '家族が亡くなった際に提出する届出'),
            (15, '火葬許可申請', '火葬を行う際に必要な許可申請'),
            (16, '年金受給停止', '受給者が死亡した際の年金停止手続き'),
        ]
        
        for proc_id, name, desc in procedures_list:
            p = Procedure.query.get(proc_id)
            if not p:
                p = Procedure(id=proc_id, name=name, description=desc)
                db.session.add(p)
        db.session.commit()

        # --- 2. 質問 (Questions) ---
        questions_list = [
            # 基本・共通質問
            (1, 1, '異動（引越し）年月日を教えてください', 'date', 2, 0, 1, 'transfer_date'),
            (2, 1, '届出年月日を教えてください', 'date', 3, 0, 2, 'report_date'),
            (3, 1, '引越し先の郵便番号', 'text', 4, 0, 3, 'new_postal_code'),
            (4, 1, '引越し先の住所', 'text', 160, 0, 4, 'new_address'),
            (5, 1, '引越し先の世帯主氏名', 'text', 6, 0, 5, 'new_head_name'),
            (6, 1, '今までの住所の郵便番号', 'text', 7, 0, 6, 'old_postal_code'),
            (7, 1, '今までの住所', 'text', 161, 0, 7, 'old_address'),
            (8, 1, '今までの住所の世帯主氏名', 'text', 9, 0, 8, 'old_head_name'),
            (9, 1, '国籍を選択してください', 'choice', None, 0, 9, 'nationality'),
            (10, 1, '本籍地を教えてください', 'text', 11, 1, 10, 'domicile'),
            (11, 1, '筆頭者氏名', 'text', 12, 0, 11, 'head_name'),
            (12, 1, '届出人氏名', 'text', 13, 0, 30, 'reporter_name'),
            (13, 1, '昼間の連絡先（携帯電話）', 'text', 230, 0, 31, 'contact_phone'),
            (14, 1, '同時に転出する方の人数を選択してください', 'choice', None, 0, 32, 'family_count'),
            (20, 1, '在留カード番号', 'text', 21, 2, 20, 'residence_card_number'),
            (21, 1, '在留資格', 'choice', 22, 2, 21, 'residence_status'),
            (22, 1, '在留期間', 'choice', 23, 2, 22, 'residence_period'),
            (23, 1, '在留期間の満了日', 'date_western', 235, 2, 23, 'residence_expiry_date'),
            (25, 1, '在留資格を入力してください', 'text', 22, 2, 25, 'residence_status'),
            
            # 同居質問
            (160, 1, '引越し先は、どなたかの家に同居（居候）しますか？', 'choice', 5, 0, 160, None),
            (161, 1, '元の住所では、どなたかの家に同居（居候）していましたか？', 'choice', 8, 0, 161, None),
            (162, 1, '同居先の世帯主の苗字（またはフルネーム）を入力してください', 'text', 5, 0, 162, 'new_address_kata'),
            (163, 1, '同居先の世帯主の苗字（またはフルネーム）を入力してください', 'text', 8, 0, 163, 'old_address_kata'),
            
            # 本人情報 (Q230-Q235)
            (230, 1, '本人のフリガナ（姓 名）', 'text', 231, 0, 230, 'applicant_furigana'),
            (231, 1, '本人の氏名（姓 名）', 'text', 232, 0, 231, 'applicant_name'),
            (232, 1, '本人の生年月日', 'date_western', 233, 0, 232, 'applicant_dob'),
            (233, 1, '本人の性別', 'choice', 14, 0, 233, 'applicant_gender'),
            (234, 1, '本人：外国籍ですか？', 'choice', 14, 0, 234, None),
            (235, 1, '本人の国籍・地域', 'text', 275, 0, 235, 'applicant_nationality'),
            (275, 1, '本人の在留区分（法30条の45の区分）', 'choice', 11, 0, 275, 'applicant_legal_status'),
            
            # 在留区分タイプ質問 (Q260-Q274)
            (260, 1, '1人目：在留区分（法30条の45の区分）', 'choice', 170, 0, 260, 'member1_legal_status'),
            (261, 1, '1人目：在留区分（法30条の45の区分）', 'choice', 171, 0, 261, 'member1_legal_status'),
            (262, 1, '2人目：在留区分（法30条の45の区分）', 'choice', 172, 0, 262, 'member2_legal_status'),
            (263, 1, '1人目：在留区分（法30条の45の区分）', 'choice', 173, 0, 263, 'member1_legal_status'),
            (264, 1, '2人目：在留区分（法30条の45の区分）', 'choice', 174, 0, 264, 'member2_legal_status'),
            (265, 1, '3人目：在留区分（法30条の45の区分）', 'choice', 175, 0, 265, 'member3_legal_status'),
            (266, 1, '1人目：在留区分（法30条の45の区分）', 'choice', 176, 0, 266, 'member1_legal_status'),
            (267, 1, '2人目：在留区分（法30条の45の区分）', 'choice', 177, 0, 267, 'member2_legal_status'),
            (268, 1, '3人目：在留区分（法30条の45の区分）', 'choice', 178, 0, 268, 'member3_legal_status'),
            (269, 1, '4人目：在留区分（法30条の45の区分）', 'choice', 179, 0, 269, 'member4_legal_status'),
            (270, 1, '1人目：在留区分（法30条の45の区分）', 'choice', 180, 0, 270, 'member1_legal_status'),
            (271, 1, '2人目：在留区分（法30条の45の区分）', 'choice', 181, 0, 271, 'member2_legal_status'),
            (272, 1, '3人目：在留区分（法30条の45の区分）', 'choice', 182, 0, 272, 'member3_legal_status'),
            (273, 1, '4人目：在留区分（法30条の45の区分）', 'choice', 183, 0, 273, 'member4_legal_status'),
            (274, 1, '5人目：在留区分（法30条の45の区分）', 'choice', 184, 0, 274, 'member5_legal_status'),
            
            # 1名パス (Q50-Q54)
            (50, 1, '1人目：フリガナ（姓 名）', 'text', 51, 0, 50, 'member1_furigana'),
            (51, 1, '1人目：氏名（姓 名）', 'text', 52, 0, 51, 'member1_name'),
            (52, 1, '1人目：生まれた日', 'date_western', 53, 0, 52, 'member1_dob'),
            (53, 1, '1人目：世帯主との続柄', 'choice', 54, 0, 53, 'member1_relation'),
            (54, 1, '1人目：性別', 'choice', 130, 0, 54, 'member1_gender'),
            
            # 2名パス (Q55-Q64)
            (55, 1, '1人目：フリガナ（姓 名）', 'text', 56, 0, 55, 'member1_furigana'),
            (56, 1, '1人目：氏名（姓 名）', 'text', 57, 0, 56, 'member1_name'),
            (57, 1, '1人目：生まれた日', 'date_western', 58, 0, 57, 'member1_dob'),
            (58, 1, '1人目：世帯主との続柄', 'choice', 59, 0, 58, 'member1_relation'),
            (59, 1, '1人目：性別', 'choice', 131, 0, 59, 'member1_gender'),
            (60, 1, '2人目：フリガナ（姓 名）', 'text', 61, 0, 60, 'member2_furigana'),
            (61, 1, '2人目：氏名（姓 名）', 'text', 62, 0, 61, 'member2_name'),
            (62, 1, '2人目：生まれた日', 'date_western', 63, 0, 62, 'member2_dob'),
            (63, 1, '2人目：世帯主との続柄', 'choice', 64, 0, 63, 'member2_relation'),
            (64, 1, '2人目：性別', 'choice', 132, 0, 64, 'member2_gender'),
            
            # 3名パス (Q65-Q79)
            (65, 1, '1人目：フリガナ（姓 名）', 'text', 66, 0, 65, 'member1_furigana'),
            (66, 1, '1人目：氏名（姓 名）', 'text', 67, 0, 66, 'member1_name'),
            (67, 1, '1人目：生まれた日', 'date_western', 68, 0, 67, 'member1_dob'),
            (68, 1, '1人目：世帯主との続柄', 'choice', 69, 0, 68, 'member1_relation'),
            (69, 1, '1人目：性別', 'choice', 133, 0, 69, 'member1_gender'),
            (70, 1, '2人目：フリガナ（姓 名）', 'text', 71, 0, 70, 'member2_furigana'),
            (71, 1, '2人目：氏名（姓 名）', 'text', 72, 0, 71, 'member2_name'),
            (72, 1, '2人目：生まれた日', 'date_western', 73, 0, 72, 'member2_dob'),
            (73, 1, '2人目：世帯主との続柄', 'choice', 74, 0, 73, 'member2_relation'),
            (74, 1, '2人目：性別', 'choice', 134, 0, 74, 'member2_gender'),
            (75, 1, '3人目：フリガナ（姓 名）', 'text', 76, 0, 75, 'member3_furigana'),
            (76, 1, '3人目：氏名（姓 名）', 'text', 77, 0, 76, 'member3_name'),
            (77, 1, '3人目：生まれた日', 'date_western', 78, 0, 77, 'member3_dob'),
            (78, 1, '3人目：世帯主との続柄', 'choice', 79, 0, 78, 'member3_relation'),
            (79, 1, '3人目：性別', 'choice', 135, 0, 79, 'member3_gender'),
            
            # 4名パス (Q80-Q99)
            (80, 1, '1人目：フリガナ（姓 名）', 'text', 81, 0, 80, 'member1_furigana'),
            (81, 1, '1人目：氏名（姓 名）', 'text', 82, 0, 81, 'member1_name'),
            (82, 1, '1人目：生まれた日', 'date_western', 83, 0, 82, 'member1_dob'),
            (83, 1, '1人目：世帯主との続柄', 'choice', 84, 0, 83, 'member1_relation'),
            (84, 1, '1人目：性別', 'choice', 136, 0, 84, 'member1_gender'),
            (85, 1, '2人目：フリガナ（姓 名）', 'text', 86, 0, 85, 'member2_furigana'),
            (86, 1, '2人目：氏名（姓 名）', 'text', 87, 0, 86, 'member2_name'),
            (87, 1, '2人目：生まれた日', 'date_western', 88, 0, 87, 'member2_dob'),
            (88, 1, '2人目：世帯主との続柄', 'choice', 89, 0, 88, 'member2_relation'),
            (89, 1, '2人目：性別', 'choice', 137, 0, 89, 'member2_gender'),
            (90, 1, '3人目：フリガナ（姓 名）', 'text', 91, 0, 90, 'member3_furigana'),
            (91, 1, '3人目：氏名（姓 名）', 'text', 92, 0, 91, 'member3_name'),
            (92, 1, '3人目：生まれた日', 'date_western', 93, 0, 92, 'member3_dob'),
            (93, 1, '3人目：世帯主との続柄', 'choice', 94, 0, 93, 'member3_relation'),
            (94, 1, '3人目：性別', 'choice', 138, 0, 94, 'member3_gender'),
            (95, 1, '4人目：フリガナ（姓 名）', 'text', 96, 0, 95, 'member4_furigana'),
            (96, 1, '4人目：氏名（姓 名）', 'text', 97, 0, 96, 'member4_name'),
            (97, 1, '4人目：生まれた日', 'date_western', 98, 0, 97, 'member4_dob'),
            (98, 1, '4人目：世帯主との続柄', 'choice', 99, 0, 98, 'member4_relation'),
            (99, 1, '4人目：性別', 'choice', 139, 0, 99, 'member4_gender'),
            
            # 5名パス (Q100-Q124)
            (100, 1, '1人目：フリガナ（姓 名）', 'text', 101, 0, 100, 'member1_furigana'),
            (101, 1, '1人目：氏名（姓 名）', 'text', 102, 0, 101, 'member1_name'),
            (102, 1, '1人目：生まれた日', 'date_western', 103, 0, 102, 'member1_dob'),
            (103, 1, '1人目：世帯主との続柄', 'choice', 104, 0, 103, 'member1_relation'),
            (104, 1, '1人目：性別', 'choice', 140, 0, 104, 'member1_gender'),
            (105, 1, '2人目：フリガナ（姓 名）', 'text', 106, 0, 105, 'member2_furigana'),
            (106, 1, '2人目：氏名（姓 名）', 'text', 107, 0, 106, 'member2_name'),
            (107, 1, '2人目：生まれた日', 'date_western', 108, 0, 107, 'member2_dob'),
            (108, 1, '2人目：世帯主との続柄', 'choice', 109, 0, 108, 'member2_relation'),
            (109, 1, '2人目：性別', 'choice', 141, 0, 109, 'member2_gender'),
            (110, 1, '3人目：フリガナ（姓 名）', 'text', 111, 0, 110, 'member3_furigana'),
            (111, 1, '3人目：氏名（姓 名）', 'text', 112, 0, 111, 'member3_name'),
            (112, 1, '3人目：生まれた日', 'date_western', 113, 0, 112, 'member3_dob'),
            (113, 1, '3人目：世帯主との続柄', 'choice', 114, 0, 113, 'member3_relation'),
            (114, 1, '3人目：性別', 'choice', 142, 0, 114, 'member3_gender'),
            (115, 1, '4人目：フリガナ（姓 名）', 'text', 116, 0, 115, 'member4_furigana'),
            (116, 1, '4人目：氏名（姓 名）', 'text', 117, 0, 116, 'member4_name'),
            (117, 1, '4人目：生まれた日', 'date_western', 118, 0, 117, 'member4_dob'),
            (118, 1, '4人目：世帯主との続柄', 'choice', 119, 0, 118, 'member4_relation'),
            (119, 1, '4人目：性別', 'choice', 143, 0, 119, 'member4_gender'),
            (120, 1, '5人目：フリガナ（姓 名）', 'text', 121, 0, 120, 'member5_furigana'),
            (121, 1, '5人目：氏名（姓 名）', 'text', 122, 0, 121, 'member5_name'),
            (122, 1, '5人目：生まれた日', 'date_western', 123, 0, 122, 'member5_dob'),
            (123, 1, '5人目：世帯主との続柄', 'choice', 124, 0, 123, 'member5_relation'),
            (124, 1, '5人目：性別', 'choice', 144, 0, 124, 'member5_gender'),
            
            # 外国籍ゲート (Q130-Q144)
            (130, 1, '1人目：外国籍ですか？', 'choice', None, 0, 130, None),
            (131, 1, '1人目：外国籍ですか？', 'choice', 60, 0, 131, None),
            (132, 1, '2人目：外国籍ですか？', 'choice', None, 0, 132, None),
            (133, 1, '1人目：外国籍ですか？', 'choice', 70, 0, 133, None),
            (134, 1, '2人目：外国籍ですか？', 'choice', 75, 0, 134, None),
            (135, 1, '3人目：外国籍ですか？', 'choice', None, 0, 135, None),
            (136, 1, '1人目：外国籍ですか？', 'choice', 85, 0, 136, None),
            (137, 1, '2人目：外国籍ですか？', 'choice', 90, 0, 137, None),
            (138, 1, '3人目：外国籍ですか？', 'choice', 95, 0, 138, None),
            (139, 1, '4人目：外国籍ですか？', 'choice', None, 0, 139, None),
            (140, 1, '1人目：外国籍ですか？', 'choice', 105, 0, 140, None),
            (141, 1, '2人目：外国籍ですか？', 'choice', 110, 0, 141, None),
            (142, 1, '3人目：外国籍ですか？', 'choice', 115, 0, 142, None),
            (143, 1, '4人目：外国籍ですか？', 'choice', 120, 0, 143, None),
            (144, 1, '5人目：外国籍ですか？', 'choice', None, 0, 144, None),
            
            # ① 国籍・地域 (Q145-Q159)
            (145, 1, '1人目：国籍・地域', 'text', 260, 0, 145, 'member1_nationality'),
            (146, 1, '1人目：国籍・地域', 'text', 261, 0, 146, 'member1_nationality'),
            (147, 1, '2人目：国籍・地域', 'text', 262, 0, 147, 'member2_nationality'),
            (148, 1, '1人目：国籍・地域', 'text', 263, 0, 148, 'member1_nationality'),
            (149, 1, '2人目：国籍・地域', 'text', 264, 0, 149, 'member2_nationality'),
            (150, 1, '3人目：国籍・地域', 'text', 265, 0, 150, 'member3_nationality'),
            (151, 1, '1人目：国籍・地域', 'text', 266, 0, 151, 'member1_nationality'),
            (152, 1, '2人目：国籍・地域', 'text', 267, 0, 152, 'member2_nationality'),
            (153, 1, '3人目：国籍・地域', 'text', 268, 0, 153, 'member3_nationality'),
            (154, 1, '4人目：国籍・地域', 'text', 269, 0, 154, 'member4_nationality'),
            (155, 1, '1人目：国籍・地域', 'text', 270, 0, 155, 'member1_nationality'),
            (156, 1, '2人目：国籍・地域', 'text', 271, 0, 156, 'member2_nationality'),
            (157, 1, '3人目：国籍・地域', 'text', 272, 0, 157, 'member3_nationality'),
            (158, 1, '4人目：国籍・地域', 'text', 273, 0, 158, 'member4_nationality'),
            (159, 1, '5人目：国籍・地域', 'text', 274, 0, 159, 'member5_nationality'),
            
            # ② 在留カード番号 (Q170-Q184)
            (170, 1, '1人目：在留カード番号', 'text', 185, 0, 170, 'member1_card_number'),
            (171, 1, '1人目：在留カード番号', 'text', 186, 0, 171, 'member1_card_number'),
            (172, 1, '2人目：在留カード番号', 'text', 187, 0, 172, 'member2_card_number'),
            (173, 1, '1人目：在留カード番号', 'text', 188, 0, 173, 'member1_card_number'),
            (174, 1, '2人目：在留カード番号', 'text', 189, 0, 174, 'member2_card_number'),
            (175, 1, '3人目：在留カード番号', 'text', 190, 0, 175, 'member3_card_number'),
            (176, 1, '1人目：在留カード番号', 'text', 191, 0, 176, 'member1_card_number'),
            (177, 1, '2人目：在留カード番号', 'text', 192, 0, 177, 'member2_card_number'),
            (178, 1, '3人目：在留カード番号', 'text', 193, 0, 178, 'member3_card_number'),
            (179, 1, '4人目：在留カード番号', 'text', 194, 0, 179, 'member4_card_number'),
            (180, 1, '1人目：在留カード番号', 'text', 195, 0, 180, 'member1_card_number'),
            (181, 1, '2人目：在留カード番号', 'text', 196, 0, 181, 'member2_card_number'),
            (182, 1, '3人目：在留カード番号', 'text', 197, 0, 182, 'member3_card_number'),
            (183, 1, '4人目：在留カード番号', 'text', 198, 0, 183, 'member4_card_number'),
            (184, 1, '5人目：在留カード番号', 'text', 199, 0, 184, 'member5_card_number'),
            
            # ④ 在留資格 (Q185-Q199)
            (185, 1, '1人目：在留資格', 'choice', None, 0, 185, 'member1_residence_status'),
            (186, 1, '1人目：在留資格', 'choice', None, 0, 186, 'member1_residence_status'),
            (187, 1, '2人目：在留資格', 'choice', None, 0, 187, 'member2_residence_status'),
            (188, 1, '1人目：在留資格', 'choice', None, 0, 188, 'member1_residence_status'),
            (189, 1, '2人目：在留資格', 'choice', None, 0, 189, 'member2_residence_status'),
            (190, 1, '3人目：在留資格', 'choice', None, 0, 190, 'member3_residence_status'),
            (191, 1, '1人目：在留資格', 'choice', None, 0, 191, 'member1_residence_status'),
            (192, 1, '2人目：在留資格', 'choice', None, 0, 192, 'member2_residence_status'),
            (193, 1, '3人目：在留資格', 'choice', None, 0, 193, 'member3_residence_status'),
            (194, 1, '4人目：在留資格', 'choice', None, 0, 194, 'member4_residence_status'),
            (195, 1, '1人目：在留資格', 'choice', None, 0, 195, 'member1_residence_status'),
            (196, 1, '2人目：在留資格', 'choice', None, 0, 196, 'member2_residence_status'),
            (197, 1, '3人目：在留資格', 'choice', None, 0, 197, 'member3_residence_status'),
            (198, 1, '4人目：在留資格', 'choice', None, 0, 198, 'member4_residence_status'),
            (199, 1, '5人目：在留資格', 'choice', None, 0, 199, 'member5_residence_status'),
            
            # ⑤ 在留期間 (Q200-Q214)
            (200, 1, '1人目：在留期間', 'choice', 215, 0, 200, 'member1_residence_period'),
            (201, 1, '1人目：在留期間', 'choice', 216, 0, 201, 'member1_residence_period'),
            (202, 1, '2人目：在留期間', 'choice', 217, 0, 202, 'member2_residence_period'),
            (203, 1, '1人目：在留期間', 'choice', 218, 0, 203, 'member1_residence_period'),
            (204, 1, '2人目：在留期間', 'choice', 219, 0, 204, 'member2_residence_period'),
            (205, 1, '3人目：在留期間', 'choice', 220, 0, 205, 'member3_residence_period'),
            (206, 1, '1人目：在留期間', 'choice', 221, 0, 206, 'member1_residence_period'),
            (207, 1, '2人目：在留期間', 'choice', 222, 0, 207, 'member2_residence_period'),
            (208, 1, '3人目：在留期間', 'choice', 223, 0, 208, 'member3_residence_period'),
            (209, 1, '4人目：在留期間', 'choice', 224, 0, 209, 'member4_residence_period'),
            (210, 1, '1人目：在留期間', 'choice', 225, 0, 210, 'member1_residence_period'),
            (211, 1, '2人目：在留期間', 'choice', 226, 0, 211, 'member2_residence_period'),
            (212, 1, '3人目：在留期間', 'choice', 227, 0, 212, 'member3_residence_period'),
            (213, 1, '4人目：在留期間', 'choice', 228, 0, 213, 'member4_residence_period'),
            (214, 1, '5人目：在留期間', 'choice', 229, 0, 214, 'member5_residence_period'),
            
            # ⑥ 在留期間の満了日 (Q215-Q229)
            (215, 1, '1人目：在留期間の満了日', 'date_western', None, 0, 215, 'member1_residence_expiry'),
            (216, 1, '1人目：在留期間の満了日', 'date_western', 60, 0, 216, 'member1_residence_expiry'),
            (217, 1, '2人目：在留期間の満了日', 'date_western', None, 0, 217, 'member2_residence_expiry'),
            (218, 1, '1人目：在留期間の満了日', 'date_western', 70, 0, 218, 'member1_residence_expiry'),
            (219, 1, '2人目：在留期間の満了日', 'date_western', 75, 0, 219, 'member2_residence_expiry'),
            (220, 1, '3人目：在留期間の満了日', 'date_western', None, 0, 220, 'member3_residence_expiry'),
            (221, 1, '1人目：在留期間の満了日', 'date_western', 85, 0, 221, 'member1_residence_expiry'),
            (222, 1, '2人目：在留期間の満了日', 'date_western', 90, 0, 222, 'member2_residence_expiry'),
            (223, 1, '3人目：在留期間の満了日', 'date_western', 95, 0, 223, 'member3_residence_expiry'),
            (224, 1, '4人目：在留期間の満了日', 'date_western', None, 0, 224, 'member4_residence_expiry'),
            (225, 1, '1人目：在留期間の満了日', 'date_western', 105, 0, 225, 'member1_residence_expiry'),
            (226, 1, '2人目：在留期間の満了日', 'date_western', 110, 0, 226, 'member2_residence_expiry'),
            (227, 1, '3人目：在留期間の満了日', 'date_western', 115, 0, 227, 'member3_residence_expiry'),
            (228, 1, '4人目：在留期間の満了日', 'date_western', 120, 0, 228, 'member4_residence_expiry'),
            (229, 1, '5人目：在留期間の満了日', 'date_western', None, 0, 229, 'member5_residence_expiry'),
        ]
        
        for qid, proc_id, txt, qtype, nxt, sit, sort, field in questions_list:
            q = Question.query.get(qid)
            if not q:
                q = Question(id=qid, procedure_id=proc_id, question_text=txt, question_type=qtype,
                             next_question_id=nxt, question_situation=sit, sort_order=sort, pdf_field=field)
                db.session.add(q)
        db.session.commit()

        # --- 3. 選択肢 (Options) ---
        options_list = [
            # Q9: 国籍
            (9, '日本国籍', 10, 1),
            (9, '外国籍', 20, 2),
            
            # Q14: 同時転出者人数
            (14, '本人のみ（0人）', None, 1),
            (14, '1名', 50, 2),
            (14, '2名', 55, 3),
            (14, '3名', 65, 4),
            (14, '4名', 80, 5),
            (14, '5名', 100, 6),
            
            # Q21: 在留資格（本人外国籍）
            (21, '永住者', 235, 1),
            (21, '特別永住者', 235, 2),
            (21, '日本人の配偶者等', None, 3),
            (21, '永住者の配偶者等', None, 4),
            (21, '定住者', None, 5),
            (21, '技術・人文知識・国際業務', None, 6),
            (21, '特定技能', None, 7),
            (21, '技能実習', None, 8),
            (21, '留学', None, 9),
            (21, '家族滞在', None, 10),
            (21, '高度専門職', None, 11),
            (21, '経営・管理', None, 12),
            (21, 'その他', 25, 13),
            
            # Q22: 在留期間（本人外国籍）
            (22, '5年', None, 1),
            (22, '3年', None, 2),
            (22, '1年', None, 3),
            (22, '6か月', None, 4),
            (22, '4か月', None, 5),
            (22, '3か月', None, 6),
            (22, '30日', None, 7),
            (22, '15日', None, 8),
            
            # Q160: 引越し先同居
            (160, 'はい', 162, 1),
            (160, 'いいえ', 5, 2),
            
            # Q161: 元の住所同居
            (161, 'はい', 163, 1),
            (161, 'いいえ', 8, 2),
            
            # Q233: 本人性別
            (233, '男', None, 1),
            (233, '女', None, 2),
            
            # Q234: 本人外国籍
            (234, '日本国籍', None, 1),
            (234, '外国籍', 235, 2),
            
            # Q275: 本人在留区分
            (275, '特別永住者', None, 1),
            (275, '中長期在留者', None, 2),
            
            # Q260-274: 在留区分タイプ
            (260, '特別永住者', None, 1),
            (260, '中長期在留者', None, 2),
            (261, '特別永住者', None, 1),
            (261, '中長期在留者', None, 2),
            (262, '特別永住者', None, 1),
            (262, '中長期在留者', None, 2),
            (263, '特別永住者', None, 1),
            (263, '中長期在留者', None, 2),
            (264, '特別永住者', None, 1),
            (264, '中長期在留者', None, 2),
            (265, '特別永住者', None, 1),
            (265, '中長期在留者', None, 2),
            (266, '特別永住者', None, 1),
            (266, '中長期在留者', None, 2),
            (267, '特別永住者', None, 1),
            (267, '中長期在留者', None, 2),
            (268, '特別永住者', None, 1),
            (268, '中長期在留者', None, 2),
            (269, '特別永住者', None, 1),
            (269, '中長期在留者', None, 2),
            (270, '特別永住者', None, 1),
            (270, '中長期在留者', None, 2),
            (271, '特別永住者', None, 1),
            (271, '中長期在留者', None, 2),
            (272, '特別永住者', None, 1),
            (272, '中長期在留者', None, 2),
            (273, '特別永住者', None, 1),
            (273, '中長期在留者', None, 2),
            (274, '特別永住者', None, 1),
            (274, '中長期在留者', None, 2),
        ]
        
        # Q130-Q144: 外国籍ゲート
        foreign_gates = [130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144]
        for qid in foreign_gates:
            options_list.append((qid, '日本国籍', None, 1))
        # 外国籍選択肢
        foreign_overrides = [(130, 145), (131, 146), (132, 147), (133, 148), (134, 149), (135, 150),
                             (136, 151), (137, 152), (138, 153), (139, 154), (140, 155), (141, 156),
                             (142, 157), (143, 158), (144, 159)]
        for gate_qid, nat_qid in foreign_overrides:
            options_list.append((gate_qid, '外国籍', nat_qid, 2))
        
        # Q53, 58, 63, 68, 73, 78, 83, 88, 93, 98, 103, 108, 113, 118, 123: 続柄
        relations = ['世帯主', '夫', '妻', '子', '父', '母', '祖父', '祖母', '兄', '弟', '姉', '妹', 
                     '夫の父', '妻の母', '子の夫', '子の妻', '夫（未届）', '妻（未届）', 'その他']
        rel_qids = [53, 58, 63, 68, 73, 78, 83, 88, 93, 98, 103, 108, 113, 118, 123]
        for qid in rel_qids:
            for idx, relation in enumerate(relations, 1):
                options_list.append((qid, relation, None, idx))
        
        # Q54, 59, 64, 69, 74, 79, 84, 89, 94, 99, 104, 109, 114, 119, 124: 性別
        gender_qids = [54, 59, 64, 69, 74, 79, 84, 89, 94, 99, 104, 109, 114, 119, 124]
        for qid in gender_qids:
            options_list.append((qid, '男', None, 1))
            options_list.append((qid, '女', None, 2))
        
        # Q185-Q199: 在留資格（非永住者）
        residence_statuses = ['日本人の配偶者等', '永住者の配偶者等', '定住者', '技術・人文知識・国際業務',
                              '特定技能', '技能実習', '留学', '家族滞在', '高度専門職', '経営・管理', 'その他']
        for qid in range(185, 200):
            for idx, status in enumerate(residence_statuses, 1):
                period_qids = {185: 200, 186: 201, 187: 202, 188: 203, 189: 204, 190: 205,
                              191: 206, 192: 207, 193: 208, 194: 209, 195: 210, 196: 211,
                              197: 212, 198: 213, 199: 214}
                options_list.append((qid, status, period_qids[qid], idx))
        
        # Q185-Q199: 永住者・特別永住者
        eternal_overrides = [
            (185, None), (186, 60), (187, None), (188, 70), (189, 75), (190, None),
            (191, 85), (192, 90), (193, 95), (194, None), (195, 105), (196, 110),
            (197, 115), (198, 120), (199, None)
        ]
        for qid, override in eternal_overrides:
            options_list.append((qid, '永住者', override, 12))
            options_list.append((qid, '特別永住者', override, 13))
        
        # Q200-Q214: 在留期間
        periods = ['5年', '3年', '1年', '6か月', '4か月', '3か月', '30日', '15日']
        for qid in range(200, 215):
            for idx, period in enumerate(periods, 1):
                options_list.append((qid, period, None, idx))
        
        # すべても選択肢を投入
        for qid, label, override, sort in options_list:
            if not QuestionOption.query.filter_by(question_id=qid, option_label=label).first():
                db.session.add(QuestionOption(question_id=qid, option_label=label,
                                             override_next_question_id=override, sort_order=sort))
        
        db.session.commit()
        print("[seed] すべてのデータ投入が完了しました。")

if __name__ == '__main__':
    seed_data()