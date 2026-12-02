import pymupdf
import os 
from dotenv import load_dotenv
load_dotenv()
pdf_path = os.getenv("pdf_path")
fin_pdf_path = os.getenv("fin_pdf_path")
# PDFを開く
print(pdf_path)
doc = pymupdf.open(pdf_path)
page = doc[0]

# 日本語フォントの設定（Windowsの場合の例）
# 他のOSや特定のフォントを使いたい場合はパスを直接指定も可能

# 数字(異動 年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (240, 87),                # 少し内側の座標に配置
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 数字(異動 月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (273, 87),                # 少し内側の座標に配置
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 数字(異動 日)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (307, 87),                # 少し内側の座標に配置
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)



# 数字(届出 年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (91, 87),                # 少し内側の座標に配置
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 数字(届出 月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (125, 87),                # 少し内側の座標に配置
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 数字(届出 日)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (158, 87),                # 少し内側の座標に配置
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)



# 新住所(郵便番号　上三桁)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "000"
text_len = len(text)

page.insert_text(
    (145, 106),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 新住所(郵便番号　下四桁)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "0000"
text_len = len(text)

page.insert_text(
    (175, 106),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 新住所(郵便番号　方)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああ"
text_len = len(text)


match text_len:         
    case 1 :
        size = 9              # フォント調整     
        x_pos = 393           # 横座標        
        text,

    case 2 :
        size = 9              # フォント調整     
        x_pos = 392           # 横座標        
        text,
    
    case 3 :
        size = 9              # フォント調整     
        x_pos = 390           # 横座標        
        text,
    
    case 4 :
        size = 9              # フォント調整     
        x_pos = 393           # 横座標        
        text,

    case 5 :
        size = 9              # フォント調整     
        x_pos = 380           # 横座標        
        text,


page.insert_text(
    (x_pos, 105),              # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 新住所(住所)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああああああああああああああああああああああああああああ"
text_len = len(text)

match text_len:
    case  6 | 7 | 8 | 9 | 10 :
        size = 13
        x_pos = 200
        text,

    case 11 | 12 :
        size = 13
        x_pos = 196
       
    
    case 13 | 14 :
        size = 13
        x_pos = 181,

    case 15 | 16:
        size = 13
        x_pos = 170

    case 17 | 18:
        size = 13
        x_pos = 165

    case 19 | 20:
        size = 13
        x_pos = 140

    case 21 | 22:
        size = 13
        x_pos = 125

    case 23 | 24:
        size = 13
        x_pos = 115

    case 25 | 26:
        size = 13
        x_pos = 100

    case 27 | 28:
        size = 13
        x_pos = 85

    case 29 | 30 | 31:
        size = 13
        x_pos = 60

    
page.insert_text(
    (x_pos, 129),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 新住所(世帯主 苗字)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 12
        x_pos = 520

    case 2:
        size = 12
        x_pos = 505

    case 3:
        size = 12
        x_pos = 495

    case 4:
        size = 12
        x_pos = 480

    case 5:
        size = 12
        x_pos = 473

page.insert_text(
    (x_pos, 127),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 新住所(世帯主 名前)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 12
        x_pos = 538

    case 2:
        size = 12
        x_pos = 539

    case 3:
        size = 12
        x_pos = 540

    case 4 | 5 :
        size = 12
        x_pos = 541

page.insert_text(
    (x_pos, 127),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 現在住所(郵便番号　上三桁)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "000"
text_len = len(text)


page.insert_text(
    (145, 160),                # 少し内側の座標に配置  (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 現在住所(郵便番号　下四桁)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "0000"
text_len = len(text)


page.insert_text(
    (175, 160),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 現在住所(郵便番号　方)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああ"
text_len = len(text)

match text_len:         
    case 1 :
        size = 9              # フォント調整     
        x_pos = 393           # 横座標        
        text,

    case 2 :
        size = 9              # フォント調整     
        x_pos = 392           # 横座標        
        text,
    
    case 3 :
        size = 9              # フォント調整     
        x_pos = 390           # 横座標        
        text,
    
    case 4 :
        size = 9              # フォント調整     
        x_pos = 393           # 横座標        
        text,

    case 5 :
        size = 9              # フォント調整     
        x_pos = 380           # 横座標        
        text,

page.insert_text(
    (x_pos, 160),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 現在住所(住所)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああああああああああああああああああああああああああああ"
text_len = len(text)

match text_len:
    case  6 | 7 | 8 | 9 | 10 :
        size = 13
        x_pos = 200
        text,

    case 11 | 12 :
        size = 13
        x_pos = 196
       
    
    case 13 | 14 :
        size = 13
        x_pos = 181,

    case 15 | 16:
        size = 13
        x_pos = 170

    case 17 | 18:
        size = 13
        x_pos = 165

    case 19 | 20:
        size = 13
        x_pos = 140

    case 21 | 22:
        size = 13
        x_pos = 125

    case 23 | 24:
        size = 13
        x_pos = 115

    case 25 | 26:
        size = 13
        x_pos = 100

    case 27 | 28:
        size = 13
        x_pos = 85

    case 29 | 30 | 31:
        size = 13
        x_pos = 60

    
page.insert_text(
    (x_pos, 189),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 現在住所(世帯主 苗字)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 12
        x_pos = 520

    case 2:
        size = 12
        x_pos = 505

    case 3:
        size = 12
        x_pos = 495

    case 4:
        size = 12
        x_pos = 480

    case 5:
        size = 12
        x_pos = 473


page.insert_text(
    (x_pos, 184),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 現在住所(世帯主 名前)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 12
        x_pos = 538

    case 2:
        size = 12
        x_pos = 539

    case 3:
        size = 12
        x_pos = 540

    case 4 | 5 :
        size = 12
        x_pos = 541

page.insert_text(
    (x_pos, 184),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)


# 本籍
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "ああああああああああああああああああああああああああああああ"
text_len = len(text)

match text_len:
    case  6 | 7 | 8 | 9 | 10 :
        size = 13
        x_pos = 200
        text,

    case 11 | 12 :
        size = 13
        x_pos = 196
       
    
    case 13 | 14 :
        size = 13
        x_pos = 181,

    case 15 | 16:
        size = 13
        x_pos = 170

    case 17 | 18:
        size = 13
        x_pos = 165

    case 19 | 20:
        size = 13
        x_pos = 140

    case 21 | 22:
        size = 13
        x_pos = 125

    case 23 | 24:
        size = 13
        x_pos = 115

    case 25 | 26:
        size = 11
        x_pos = 100

    case 27 | 28:
        size = 11
        x_pos = 85

    case 29 | 30 | 31:
        size = 11
        x_pos = 60

    
page.insert_text(
    (x_pos, 232),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 筆頭者(苗字)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 11
        x_pos = 458

    case 2:
        size = 11
        x_pos = 448

    case 3:
        size = 11
        x_pos = 438

    case 4:
        size = 11
        x_pos = 424

    case 5:
        size = 11
        x_pos = 412


page.insert_text(
    (x_pos, 232),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)


# 筆頭者(名前)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 11
        x_pos = 474

    case 2:
        size = 11
        x_pos = 478

    case 3 | 4 | 5:
        size = 11
        x_pos = 480

    
page.insert_text(
    (x_pos, 232),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)


# チェックボックス(届人 本人)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "✓"
text_len = len(text)


page.insert_text(
    (617, 125),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# チェックボックス(届人 世帯主)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "✓"
text_len = len(text)


page.insert_text(
    (617, 138),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 氏名 (届人 苗字)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 11
        x_pos = 665

    case 2:
        size = 11
        x_pos = 663

    case 3:
        size = 11
        x_pos = 662

    case 4:
        size = 11
        x_pos = 661

    case 5:
        size = 11
        x_pos = 660 


page.insert_text(
    (x_pos, 132),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)


# 氏名 (届人 名前)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 11
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 11
        x_pos = 755

    case 2:
        size = 11
        x_pos = 745

    case 3:
        size = 11
        x_pos = 735

    case 4:
        size = 11
        x_pos = 725

    case 5:
        size = 11
        x_pos = 720

page.insert_text(
    (720, 132),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)


# 昼間の連絡先 (最初)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "000"
text_len = len(text)


page.insert_text(
    (636, 192),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 昼間の連絡先 (真ん中)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "0000"
text_len = len(text)


page.insert_text(
    (685, 192),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 昼間の連絡先 (最後)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "0000"
text_len = len(text)


page.insert_text(
    (736, 192),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)


# 1 氏名
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 13
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 13
        x_pos = 140

    case 2:
        size = 13
        x_pos = 128

    case 3:
        size = 13
        x_pos = 112

    case 4:
        size = 13
        x_pos = 100

    case 5:
        size = 13
        x_pos = 88

page.insert_text(
    (x_pos, 320),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 1氏名(名前) 
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 13
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 13
        x_pos = 158

    case 2 | 5:
        size = 13
        x_pos = 160

    case 3:
        size = 13
        x_pos = 162

    case 4:
        size = 13
        x_pos = 161


page.insert_text(
    (x_pos, 320),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 1 氏名(フリガナ 苗字)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 9
        x_pos = 112
    
    case 3: 
        size = 9
        x_pos = 108

    case 4:
        size = 9
        x_pos = 98

    case 5:
        size = 9
        x_pos = 96
    
    case 6:
        size = 9
        x_pos = 92
    
    case 7:
        size = 9
        x_pos = 84

    case 8 | 9:
        size = 9
        x_pos = 78

page.insert_text(
    (x_pos, 295),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 1 氏名 (フリガナ 名前)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 9
        x_pos = 178
    
    case 3: 
        size = 9
        x_pos = 174

    case 4:
        size = 9
        x_pos = 170

    case 5:
        size = 9
        x_pos = 168
    
    case 6:
        size = 9
        x_pos = 165
    
    case 7 | 8 | 9:
        size = 9
        x_pos = 166

    
page.insert_text(
    (x_pos, 295),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "0000"
text_len = len(text)


page.insert_text(
    (265, 305),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "00"
text_len = len(text)


page.insert_text(
    (312, 305),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(日)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "00"
text_len = len(text)


page.insert_text(
    (342, 305),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 続柄(第一)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 14
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 14
        x_pos = 289
    
    case 2:
        size = 14
        x_pos = 283

    case 3:
        size = 14
        x_pos = 278

    case 4:
        size = 12
        x_pos = 272

    case 5:
        size = 10
        x_pos = 270
    
page.insert_text(
    (x_pos, 325),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 続柄(第二)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 12
        x_pos = 339
    
    case 2:
        size = 12
        x_pos = 335

    case 3:
        size = 11
        x_pos = 328

    case 4:
        size = 10
        x_pos = 325

    case 5:
        size = 8
        x_pos = 325

page.insert_text(
    (x_pos, 325),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 2 氏名
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 13
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 13
        x_pos = 140

    case 2:
        size = 13
        x_pos = 128

    case 3:
        size = 13
        x_pos = 112

    case 4:
        size = 13
        x_pos = 100

    case 5:
        size = 13
        x_pos = 88

page.insert_text(
    (x_pos, 370),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 2 氏名(名前)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 13
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 13
        x_pos = 158

    case 2 | 5:
        size = 13
        x_pos = 160

    case 3:
        size = 13
        x_pos = 162

    case 4:
        size = 13
        x_pos = 161


page.insert_text(
    (x_pos, 370),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 氏名(フリガナ)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 9
        x_pos = 112
    
    case 3: 
        size = 9
        x_pos = 108

    case 4:
        size = 9
        x_pos = 98

    case 5:
        size = 9
        x_pos = 96
    
    case 6:
        size = 9
        x_pos = 92
    
    case 7:
        size = 9
        x_pos = 84

    case 8 | 9:
        size = 9
        x_pos = 78

page.insert_text(
    (x_pos, 345),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 氏名 (フリガナ 名前)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 9
        x_pos = 178
    
    case 3: 
        size = 9
        x_pos = 174

    case 4:
        size = 9
        x_pos = 170

    case 5:
        size = 9
        x_pos = 168
    
    case 6:
        size = 9
        x_pos = 165
    
    case 7 | 8 | 9:
        size = 9
        x_pos = 166

    
page.insert_text(
    (x_pos, 345),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "0000"
text_len = len(text)


page.insert_text(
    (265, 355),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "00"
text_len = len(text)


page.insert_text(
    (312, 355),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(日)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "00"
text_len = len(text)


page.insert_text(
    (342, 355),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 続柄(第一)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 14
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 14
        x_pos = 289
    
    case 2:
        size = 14
        x_pos = 283

    case 3:
        size = 14
        x_pos = 278

    case 4:
        size = 12
        x_pos = 272

    case 5:
        size = 10
        x_pos = 270
    
page.insert_text(
    (x_pos, 375),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 続柄(第二)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 14
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 12
        x_pos = 339
    
    case 2:
        size = 12
        x_pos = 335

    case 3:
        size = 11
        x_pos = 328

    case 4:
        size = 10
        x_pos = 325

    case 5:
        size = 8
        x_pos = 325

page.insert_text(
    (x_pos, 375),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 氏名
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 13
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 13
        x_pos = 140

    case 2:
        size = 13
        x_pos = 128

    case 3:
        size = 13
        x_pos = 112

    case 4:
        size = 13
        x_pos = 100

    case 5:
        size = 13
        x_pos = 88

page.insert_text(
    (x_pos, 418),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 氏名(名前)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 13
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 13
        x_pos = 158

    case 2 | 5:
        size = 13
        x_pos = 160

    case 3:
        size = 13
        x_pos = 162

    case 4:
        size = 13
        x_pos = 161


page.insert_text(
    (x_pos, 418),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 氏名(フリガナ)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 9
        x_pos = 112
    
    case 3: 
        size = 9
        x_pos = 108

    case 4:
        size = 9
        x_pos = 98

    case 5:
        size = 9
        x_pos = 96
    
    case 6:
        size = 9
        x_pos = 92
    
    case 7:
        size = 9
        x_pos = 84

    case 8 | 9:
        size = 9
        x_pos = 78

page.insert_text(
    (x_pos, 393),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 氏名 (フリガナ 名前)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 9
        x_pos = 178
    
    case 3: 
        size = 9
        x_pos = 174

    case 4:
        size = 9
        x_pos = 170

    case 5:
        size = 9
        x_pos = 168
    
    case 6:
        size = 9
        x_pos = 165
    
    case 7 | 8 | 9:
        size = 9
        x_pos = 166

    
page.insert_text(
    (x_pos, 393),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "0000"
text_len = len(text)


page.insert_text(
    (265, 403),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "00"
text_len = len(text)


page.insert_text(
    (312, 403),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(日)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "00"
text_len = len(text)


page.insert_text(
    (342, 403),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 続柄(第一)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 14
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 14
        x_pos = 289
    
    case 2:
        size = 14
        x_pos = 283

    case 3:
        size = 14
        x_pos = 278

    case 4:
        size = 12
        x_pos = 272

    case 5:
        size = 10
        x_pos = 270
    
page.insert_text(
    (x_pos, 425),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 続柄(第二)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 14
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 12
        x_pos = 339
    
    case 2:
        size = 12
        x_pos = 335

    case 3:
        size = 11
        x_pos = 328

    case 4:
        size = 10
        x_pos = 325

    case 5:
        size = 8
        x_pos = 325

page.insert_text(
    (x_pos, 425),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 4 氏名
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 13
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 13
        x_pos = 140

    case 2:
        size = 13
        x_pos = 128

    case 3:
        size = 13
        x_pos = 112

    case 4:
        size = 13
        x_pos = 100

    case 5:
        size = 13
        x_pos = 88

page.insert_text(
    (x_pos, 466),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 4 氏名(名前)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 13
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 13
        x_pos = 158

    case 2 | 5:
        size = 13
        x_pos = 160

    case 3:
        size = 13
        x_pos = 162

    case 4:
        size = 13
        x_pos = 161


page.insert_text(
    (x_pos, 466),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 4 氏名(フリガナ)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 9
        x_pos = 112
    
    case 3: 
        size = 9
        x_pos = 108

    case 4:
        size = 9
        x_pos = 98

    case 5:
        size = 9
        x_pos = 96
    
    case 6:
        size = 9
        x_pos = 92
    
    case 7:
        size = 9
        x_pos = 84

    case 8 | 9:
        size = 9
        x_pos = 78

page.insert_text(
    (x_pos, 442),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 4 氏名 (フリガナ 名前)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 9
        x_pos = 178
    
    case 3: 
        size = 9
        x_pos = 174

    case 4:
        size = 9
        x_pos = 170

    case 5:
        size = 9
        x_pos = 168
    
    case 6:
        size = 9
        x_pos = 165
    
    case 7 | 8 | 9:
        size = 9
        x_pos = 166

    
page.insert_text(
    (x_pos, 442),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "0000"
text_len = len(text)


page.insert_text(
    (265, 453),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "00"
text_len = len(text)


page.insert_text(
    (312, 453),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(日)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "00"
text_len = len(text)


page.insert_text(
    (342, 453),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 続柄(第一)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 14
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 14
        x_pos = 289
    
    case 2:
        size = 14
        x_pos = 283

    case 3:
        size = 14
        x_pos = 278

    case 4:
        size = 12
        x_pos = 272

    case 5:
        size = 10
        x_pos = 270
    
page.insert_text(
    (x_pos, 475),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 続柄(第二)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 14
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 12
        x_pos = 339
    
    case 2:
        size = 12
        x_pos = 335

    case 3:
        size = 11
        x_pos = 328

    case 4:
        size = 10
        x_pos = 325

    case 5:
        size = 8
        x_pos = 325

page.insert_text(
    (x_pos, 473),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 氏名
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 13
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 13
        x_pos = 140

    case 2:
        size = 13
        x_pos = 128

    case 3:
        size = 13
        x_pos = 112

    case 4:
        size = 13
        x_pos = 100

    case 5:
        size = 13
        x_pos = 88

page.insert_text(
    (x_pos, 516),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 氏名(名前)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 13
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 13
        x_pos = 158

    case 2 | 5:
        size = 13
        x_pos = 160

    case 3:
        size = 13
        x_pos = 162

    case 4:
        size = 13
        x_pos = 161


page.insert_text(
    (x_pos, 516),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 氏名(フリガナ)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 9
        x_pos = 112
    
    case 3: 
        size = 9
        x_pos = 108

    case 4:
        size = 9
        x_pos = 98

    case 5:
        size = 9
        x_pos = 96
    
    case 6:
        size = 9
        x_pos = 92
    
    case 7:
        size = 9
        x_pos = 84

    case 8 | 9:
        size = 9
        x_pos = 78

page.insert_text(
    (x_pos, 491),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 氏名 (フリガナ 名前)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 9
text = "あああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 9
        x_pos = 178
    
    case 3: 
        size = 9
        x_pos = 174

    case 4:
        size = 9
        x_pos = 170

    case 5:
        size = 9
        x_pos = 168
    
    case 6:
        size = 9
        x_pos = 165
    
    case 7 | 8 | 9:
        size = 9
        x_pos = 166

    
page.insert_text(
    (x_pos, 491),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "0000"
text_len = len(text)

page.insert_text(
    (265, 501),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "00"
text_len = len(text)

page.insert_text(
    (312, 501),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 生まれた年(日)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "00"
text_len = len(text)


page.insert_text(
    (342, 501),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 続柄(第一)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 14
        x_pos = 289
    
    case 2:
        size = 14
        x_pos = 283

    case 3:
        size = 14
        x_pos = 278

    case 4:
        size = 12
        x_pos = 272

    case 5:
        size = 10
        x_pos = 272
    
page.insert_text(
    (x_pos, 520),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 続柄(第二)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 14
text = "あああああ"
text_len = len(text)

match text_len:
    case 1:
        size = 12
        x_pos = 339
    
    case 2:
        size = 12
        x_pos = 335

    case 3:
        size = 11
        x_pos = 328

    case 4:
        size = 10
        x_pos = 325

    case 5:
        size = 8
        x_pos = 325

page.insert_text(
    (x_pos, 521),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)



# 1 外国籍の場合の記入
# 1 国籍
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "あああああああああああああああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 12
        x_pos = 405
    
    case 3:
        size = 13
        x_pos = 400

    case 4:
        size = 13
        x_pos = 396

    case 5:
        size = 13
        x_pos = 392

    case 6:
        size = 13
        x_pos = 386

    case 7:
        size = 11
        x_pos = 384

    case 8:
        size = 10
        x_pos = 382

    case 9:
        size = 9
        x_pos = 380

    case 10:
        size = 8.5
        x_pos = 379
    
    case 11:
        size = 8
        x_pos = 378

    case 12:
        size = 7.5
        x_pos = 377

    case 13:
        size = 6.8
        x_pos = 378

    case 14:
        size = 6.3
        x_pos = 378

    case 15:
        size = 5.8
        x_pos = 378

    case 16:
        size = 5.5
        x_pos  =378

    case 17:
        size = 5.1
        x_pos = 379

    case 18:
        size = 4.8
        x_pos = 380

    case 19:
        size = 4.6
        x_pos = 378

    case 20:
        size = 4.4
        x_pos = 378
    
    case 21:
        size = 4.2
        x_pos = 378

page.insert_text(
    (x_pos, 295),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 2　在留カード番号
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "AB00000000CD"
text_len = len(text)


page.insert_text(
    (394, 312),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 特永
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "✓"
text_len = len(text)


page.insert_text(
    (379, 327),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 中長
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "✓"
text_len = len(text)


page.insert_text(
    (408, 327),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 4 在留資格
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "ああ"
text_len = len(text)

match text_len:
    case 2:
        size = 12
        x_pos = 505
    
    case 3:
        size = 13
        x_pos = 495

    case 4:
        size = 13
        x_pos = 489

    case 5:
        size = 13
        x_pos = 485

    case 6:
        size = 13
        x_pos = 479

    case 7:
        size = 11
        x_pos = 479

    case 8:
        size = 10
        x_pos = 477

    case 9:
        size = 9
        x_pos = 477

    case 10:
        size = 8.5
        x_pos = 477
    
    case 11:
        size = 8
        x_pos = 477

    case 12:
        size = 7.3
        x_pos = 477

    case 13:
        size = 6.8
        x_pos = 477

    case 14:
        size = 6.3
        x_pos = 477

    case 15:
        size = 5.8
        x_pos = 477

    case 16:
        size = 5.5
        x_pos  = 477

    case 17:
        size = 5.1
        x_pos = 477

    case 18:
        size = 4.8
        x_pos = 477

    case 19:
        size = 4.6
        x_pos = 477

    case 20:
        size = 4.4
        x_pos = 477
    
    case 21:
        size = 4.2
        x_pos = 477

page.insert_text(
    (x_pos, 295),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間　(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "0000"
text_len = len(text)


page.insert_text(
    (480, 312),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間 (月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)


page.insert_text(
    (518, 312),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間 (日)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)


page.insert_text(
    (547, 312),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "0000"
text_len = len(text)


page.insert_text(
    (480, 328),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間 (月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)


page.insert_text(
    (518, 328),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間 (日) 
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (547, 328),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)


# 2 外国籍の場合の記入
# 1 国籍
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "あああああああああああああああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 12
        x_pos = 405
    
    case 3:
        size = 13
        x_pos = 400

    case 4:
        size = 13
        x_pos = 396

    case 5:
        size = 13
        x_pos = 392

    case 6:
        size = 13
        x_pos = 386

    case 7:
        size = 11
        x_pos = 384

    case 8:
        size = 10
        x_pos = 382

    case 9:
        size = 9
        x_pos = 380

    case 10:
        size = 8.5
        x_pos = 379
    
    case 11:
        size = 8
        x_pos = 378

    case 12:
        size = 7.5
        x_pos = 377

    case 13:
        size = 6.8
        x_pos = 378

    case 14:
        size = 6.3
        x_pos = 378

    case 15:
        size = 5.8
        x_pos = 378

    case 16:
        size = 5.5
        x_pos  =378

    case 17:
        size = 5.1
        x_pos = 379

    case 18:
        size = 4.8
        x_pos = 380

    case 19:
        size = 4.6
        x_pos = 378

    case 20:
        size = 4.4
        x_pos = 378
    
    case 21:
        size = 4.2
        x_pos = 378

page.insert_text(
    (x_pos, 345),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 2　在留カード番号
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "AB00000000CD"
text_len = len(text)

page.insert_text(
    (394, 361),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 特永
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "✓"
text_len = len(text)

page.insert_text(
    (379, 375),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 中長
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "✓"
text_len = len(text)

page.insert_text(
    (408, 375),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 4 在留資格
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "ああ"
text_len = len(text)

match text_len:
    case 2:
        size = 12
        x_pos = 505
    
    case 3:
        size = 13
        x_pos = 495

    case 4:
        size = 13
        x_pos = 489

    case 5:
        size = 13
        x_pos = 485

    case 6:
        size = 13
        x_pos = 479

    case 7:
        size = 11
        x_pos = 479

    case 8:
        size = 10
        x_pos = 477

    case 9:
        size = 9
        x_pos = 477

    case 10:
        size = 8.5
        x_pos = 477
    
    case 11:
        size = 8
        x_pos = 477

    case 12:
        size = 7.3
        x_pos = 477

    case 13:
        size = 6.8
        x_pos = 477

    case 14:
        size = 6.3
        x_pos = 477

    case 15:
        size = 5.8
        x_pos = 477

    case 16:
        size = 5.5
        x_pos  = 477

    case 17:
        size = 5.1
        x_pos = 477

    case 18:
        size = 4.8
        x_pos = 477

    case 19:
        size = 4.6
        x_pos = 477

    case 20:
        size = 4.4
        x_pos = 477
    
    case 21:
        size = 4.2
        x_pos = 477

page.insert_text(
    (x_pos, 344),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間　(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "0000"
text_len = len(text)

page.insert_text(
    (480, 360),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間 (月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (518, 360),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間 (日)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (547, 360),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "0000"
text_len = len(text)

page.insert_text(
    (480, 376),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間 (月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (518, 376),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間 (日) 
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (547, 376),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)


# 3 外国籍の場合の記入
# 1 国籍
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "あああああああああああああああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 12
        x_pos = 405
    
    case 3:
        size = 13
        x_pos = 400

    case 4:
        size = 13
        x_pos = 396

    case 5:
        size = 13
        x_pos = 392

    case 6:
        size = 13
        x_pos = 386

    case 7:
        size = 11
        x_pos = 384

    case 8:
        size = 10
        x_pos = 382

    case 9:
        size = 9
        x_pos = 380

    case 10:
        size = 8.5
        x_pos = 379
    
    case 11:
        size = 8
        x_pos = 378

    case 12:
        size = 7.5
        x_pos = 377

    case 13:
        size = 6.8
        x_pos = 378

    case 14:
        size = 6.3
        x_pos = 378

    case 15:
        size = 5.8
        x_pos = 378

    case 16:
        size = 5.5
        x_pos  =378

    case 17:
        size = 5.1
        x_pos = 379

    case 18:
        size = 4.8
        x_pos = 380

    case 19:
        size = 4.6
        x_pos = 378

    case 20:
        size = 4.4
        x_pos = 378
    
    case 21:
        size = 4.2
        x_pos = 378

page.insert_text(
    (x_pos, 393),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 2　在留カード番号
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "AB00000000CD"
text_len = len(text)

page.insert_text(
    (394, 410),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 特永
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "✓"
text_len = len(text)

page.insert_text(
    (379, 424),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 中長
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "✓"
text_len = len(text)

page.insert_text(
    (408, 424),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 4 在留資格
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "ああ"
text_len = len(text)

match text_len:
    case 2:
        size = 12
        x_pos = 505
    
    case 3:
        size = 13
        x_pos = 495

    case 4:
        size = 13
        x_pos = 489

    case 5:
        size = 13
        x_pos = 485

    case 6:
        size = 13
        x_pos = 479

    case 7:
        size = 11
        x_pos = 479

    case 8:
        size = 10
        x_pos = 477

    case 9:
        size = 9
        x_pos = 477

    case 10:
        size = 8.5
        x_pos = 477
    
    case 11:
        size = 8
        x_pos = 477

    case 12:
        size = 7.3
        x_pos = 477

    case 13:
        size = 6.8
        x_pos = 477

    case 14:
        size = 6.3
        x_pos = 477

    case 15:
        size = 5.8
        x_pos = 477

    case 16:
        size = 5.5
        x_pos  = 477

    case 17:
        size = 5.1
        x_pos = 477

    case 18:
        size = 4.8
        x_pos = 477

    case 19:
        size = 4.6
        x_pos = 477

    case 20:
        size = 4.4
        x_pos = 477
    
    case 21:
        size = 4.2
        x_pos = 477

page.insert_text(
    (x_pos, 392),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間　(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "0000"
text_len = len(text)

page.insert_text(
    (480, 409),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間 (月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (518, 409),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間 (日)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (547, 409),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "0000"
text_len = len(text)

page.insert_text(
    (480, 425),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間 (月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (518, 425),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間 (日) 
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (547, 425),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)


# 4 外国籍の場合の記入
# 1 国籍
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "あああああああああああああああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 12
        x_pos = 405
    
    case 3:
        size = 13
        x_pos = 400

    case 4:
        size = 13
        x_pos = 396

    case 5:
        size = 13
        x_pos = 392

    case 6:
        size = 13
        x_pos = 386

    case 7:
        size = 11
        x_pos = 384

    case 8:
        size = 10
        x_pos = 382

    case 9:
        size = 9
        x_pos = 380

    case 10:
        size = 8.5
        x_pos = 379
    
    case 11:
        size = 8
        x_pos = 378

    case 12:
        size = 7.5
        x_pos = 377

    case 13:
        size = 6.8
        x_pos = 378

    case 14:
        size = 6.3
        x_pos = 378

    case 15:
        size = 5.8
        x_pos = 378

    case 16:
        size = 5.5
        x_pos  =378

    case 17:
        size = 5.1
        x_pos = 379

    case 18:
        size = 4.8
        x_pos = 380

    case 19:
        size = 4.6
        x_pos = 378

    case 20:
        size = 4.4
        x_pos = 378
    
    case 21:
        size = 4.2
        x_pos = 378

page.insert_text(
    (x_pos, 443),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 2　在留カード番号
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "AB00000000CD"
text_len = len(text)


page.insert_text(
    (394, 458),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 特永
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "✓"
text_len = len(text)

page.insert_text(
    (379, 472),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 中長
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "✓"
text_len = len(text)

page.insert_text(
    (408, 472),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 4 在留資格
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "ああ"
text_len = len(text)

match text_len:
    case 2:
        size = 12
        x_pos = 505
    
    case 3:
        size = 13
        x_pos = 495

    case 4:
        size = 13
        x_pos = 489

    case 5:
        size = 13
        x_pos = 485

    case 6:
        size = 13
        x_pos = 479

    case 7:
        size = 11
        x_pos = 479

    case 8:
        size = 10
        x_pos = 477

    case 9:
        size = 9
        x_pos = 477

    case 10:
        size = 8.5
        x_pos = 477
    
    case 11:
        size = 8
        x_pos = 477

    case 12:
        size = 7.3
        x_pos = 477

    case 13:
        size = 6.8
        x_pos = 477

    case 14:
        size = 6.3
        x_pos = 477

    case 15:
        size = 5.8
        x_pos = 477

    case 16:
        size = 5.5
        x_pos  = 477

    case 17:
        size = 5.1
        x_pos = 477

    case 18:
        size = 4.8
        x_pos = 477

    case 19:
        size = 4.6
        x_pos = 477

    case 20:
        size = 4.4
        x_pos = 477
    
    case 21:
        size = 4.2
        x_pos = 477

page.insert_text(
    (x_pos, 442),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間　(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "0000"
text_len = len(text)

page.insert_text(
    (480, 457),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間 (月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (518, 457),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間 (日)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (547, 457),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "0000"
text_len = len(text)

page.insert_text(
    (480, 473),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間 (月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (518, 473),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間 (日) 
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (547, 473),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)


# 5 外国籍の場合の記入
# 1 国籍
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "あああああああああああああああああああああ"
text_len = len(text)

match text_len:
    case 2:
        size = 12
        x_pos = 405
    
    case 3:
        size = 13
        x_pos = 400

    case 4:
        size = 13
        x_pos = 396

    case 5:
        size = 13
        x_pos = 392

    case 6:
        size = 13
        x_pos = 386

    case 7:
        size = 11
        x_pos = 384

    case 8:
        size = 10
        x_pos = 382

    case 9:
        size = 9
        x_pos = 380

    case 10:
        size = 8.5
        x_pos = 379
    
    case 11:
        size = 8
        x_pos = 378

    case 12:
        size = 7.5
        x_pos = 377

    case 13:
        size = 6.8
        x_pos = 378

    case 14:
        size = 6.3
        x_pos = 378

    case 15:
        size = 5.8
        x_pos = 378

    case 16:
        size = 5.5
        x_pos  =378

    case 17:
        size = 5.1
        x_pos = 379

    case 18:
        size = 4.8
        x_pos = 380

    case 19:
        size = 4.6
        x_pos = 378

    case 20:
        size = 4.4
        x_pos = 378
    
    case 21:
        size = 4.2
        x_pos = 378

page.insert_text(
    (x_pos, 491),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 2　在留カード番号
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "AB00000000CD"
text_len = len(text)

page.insert_text(
    (394, 506),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 特永
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "✓"
text_len = len(text)

page.insert_text(
    (379, 520),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 3 中長
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "✓"
text_len = len(text)

page.insert_text(
    (408, 520),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 4 在留資格
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 12
text = "ああ"
text_len = len(text)

match text_len:
    case 2:
        size = 12
        x_pos = 505
    
    case 3:
        size = 13
        x_pos = 495

    case 4:
        size = 13
        x_pos = 489

    case 5:
        size = 13
        x_pos = 485

    case 6:
        size = 13
        x_pos = 479

    case 7:
        size = 11
        x_pos = 479

    case 8:
        size = 10
        x_pos = 477

    case 9:
        size = 9
        x_pos = 477

    case 10:
        size = 8.5
        x_pos = 477
    
    case 11:
        size = 8
        x_pos = 477

    case 12:
        size = 7.3
        x_pos = 477

    case 13:
        size = 6.8
        x_pos = 477

    case 14:
        size = 6.3
        x_pos = 477

    case 15:
        size = 5.8
        x_pos = 477

    case 16:
        size = 5.5
        x_pos  = 477

    case 17:
        size = 5.1
        x_pos = 477

    case 18:
        size = 4.8
        x_pos = 477

    case 19:
        size = 4.6
        x_pos = 477

    case 20:
        size = 4.4
        x_pos = 477
    
    case 21:
        size = 4.2
        x_pos = 477

page.insert_text(
    (x_pos, 490),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間　(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "0000"
text_len = len(text)

page.insert_text(
    (480, 505),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間 (月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (518, 505),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 5 在留期間 (日)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (547, 505),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間(年)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "0000"
text_len = len(text)

page.insert_text(
    (480, 521),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間 (月)
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (518, 521),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)

# 6 在留満了期間 (日) 
font_path = "C:/Windows/Fonts/msgothic.ttc"
size = 10
text = "00"
text_len = len(text)

page.insert_text(
    (547, 521),                # 少し内側の座標に配置 (横,縦)
    text,
    fontname="ms-gothic",      # フォント名を指定
    fontfile=font_path,        # フォントファイルを読み込み
    fontsize=size,             # 現実的なサイズに変更
    color=(1, 0, 0)            # 動作確認用に赤色(RGB)に設定
)


# 保存
doc.save(fin_pdf_path)
print("Don't give up!")
doc.close()
 