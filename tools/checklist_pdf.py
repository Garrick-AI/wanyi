#!/usr/bin/env python3
"""Build the free printable checklist: assets/free/wanyi-30-day-checklist.pdf

Page 1: what to do in the first 30 days (tick boxes), from guides/hk-after-death-checklist.html.
Page 2: blank "where things are" sheet the family fills in by hand.
Usage: python3 tools/checklist_pdf.py
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

ROOT = os.path.join(os.path.dirname(__file__), '..')
OUT = os.path.join(ROOT, 'assets', 'free', 'wanyi-30-day-checklist.pdf')
pdfmetrics.registerFont(TTFont('S', os.path.join(ROOT, 'fonts', 'sans.ttf')))

INK = HexColor('#3B302A'); MUTED = HexColor('#7A6A60'); ACCENT = HexColor('#C26A4A')
PEACH = HexColor('#FBEBDD'); LINE = HexColor('#E8D5C6')
W, H = A4; M = 46
SITE = 'garrick-ai.github.io/wanyi'
LINK = 'https://garrick-ai.github.io/wanyi/?utm_source=checklist-pdf'

PHASES = [
    ('首 24 小時：確認死亡', [
        '在醫院離世：向醫生取得《死因醫學證明書》（表格 18）',
        '意外或死因不明：等候死因裁判官指示，才辦後續手續及喪禮',
        '通知直系親屬，分工處理接下來的事',
    ]),
    ('14 日內：辦理死亡登記（入境處，可網上辦理）', [
        '準備：表格 18、死者身份證或旅行證件、申報人身份證',
        '準備死者的職業、國籍、婚姻狀況等資料',
        '登記免費；死亡證明書每份 140 元，可一次過多申請幾份副本',
    ]),
    ('喪禮安排', [
        '按家人生前意願（宗教儀式、火化或土葬、骨灰安排）聯絡殯儀服務',
        '整理需要通知的親友及同事名單',
    ]),
    ('首兩至四星期：通知各機構', [
        '銀行：聯名戶口一般轉給尚存持有人；個人戶口要等遺產手續',
        '保險公司：按保單逐一申索（可翻查月結單的定期扣款找保單）',
        '強積金：由遺產代理人憑授予書經「積金易」申索',
        '僱主、稅務局、按揭銀行、信用卡公司',
        '取消或轉名電話、串流平台等定期扣款',
    ]),
    ('處理遺產', [
        '有遺囑：由遺囑執行人申請「遺囑認證書」',
        '沒有遺囑：由合資格親屬申請「遺產管理書」',
        '遺產全為款項且不超過 5 萬元：可向民政事務總署申請確認通知書',
        '只有存款及／或強積金且不超過 15 萬元：可找遺產承辦處公眾申請組',
        '涉及物業、海外資產或家人有爭議：建議委託律師',
    ]),
]

SHEET = [
    ('銀行戶口', '銀行 / 戶口類別（聯名或個人）'),
    ('保險', '保險公司 / 保單號碼 / 經紀電話'),
    ('強積金 / 公積金', '受託人 / 計劃名稱'),
    ('物業', '地址 / 聯名或獨名 / 按揭銀行'),
    ('遺囑', '有沒有？正本放在哪裡 / 律師'),
    ('重要文件', '身份證、出世紙、結婚證書、樓契放在哪裡'),
    ('定期扣款', '電話、串流、會籍、信用卡'),
    ('要通知的人', '親友、同事、會計師、律師'),
]


def footer(c, page):
    c.setStrokeColor(LINE); c.line(M, 52, W - M, 52)
    c.setFont('S', 8.5); c.setFillColor(MUTED)
    c.drawString(M, 38, '本清單只供一般參考，並不構成法律意見；手續及收費或有更新，請以政府部門最新公布為準。')
    c.drawRightString(W - M, 24, f'萬一手冊　{SITE}　·　{page}/2')


def header(c, kicker, title, sub):
    c.setFillColor(ACCENT); c.setFont('S', 10.5); c.drawString(M, H - 58, kicker)
    c.setFillColor(INK); c.setFont('S', 24); c.drawString(M, H - 92, title)
    c.setFillColor(MUTED); c.setFont('S', 10.5); c.drawString(M, H - 114, sub)
    c.setFillColor(ACCENT); c.rect(M, H - 128, 34, 3, stroke=0, fill=1)


def page1(c):
    header(c, '萬一手冊｜免費列印清單', '家人離世後：首 30 日手續清單',
           '按時間順序列出香港的主要手續。做完一項，就剔一項，慢慢來。')
    y = H - 160
    for title, items in PHASES:
        c.setFillColor(PEACH); c.roundRect(M, y - 6, W - 2 * M, 22, 6, stroke=0, fill=1)
        c.setFillColor(ACCENT); c.setFont('S', 12); c.drawString(M + 10, y + 1, title)
        y -= 26
        c.setFont('S', 10.5)
        for it in items:
            c.setStrokeColor(ACCENT); c.setLineWidth(1); c.rect(M + 10, y - 2, 10, 10, stroke=1, fill=0)
            c.setFillColor(INK); c.drawString(M + 30, y, it)
            y -= 19
        y -= 8
    footer(c, 1)


def page2(c):
    header(c, '萬一手冊｜免費列印清單', '先記低：東西放在哪裡',
           '辦手續時最難的，往往是不知道東西在哪裡。趁今天有空，先用筆寫下來。')
    y = H - 160
    rowh = 66
    for title, hint in SHEET:
        c.setStrokeColor(LINE); c.setLineWidth(1)
        c.roundRect(M, y - rowh + 14, W - 2 * M, rowh - 4, 8, stroke=1, fill=0)
        c.setFillColor(ACCENT); c.setFont('S', 11.5); c.drawString(M + 12, y - 6, title)
        c.setFillColor(MUTED); c.setFont('S', 9); c.drawString(M + 12, y - 21, hint)
        c.setStrokeColor(LINE)
        for k in range(2):
            ly = y - 34 - k * 12
            c.line(M + 12, ly, W - M - 12, ly)
        y -= rowh
    y -= 6
    c.setFillColor(PEACH); c.roundRect(M, y - 44, W - 2 * M, 50, 8, stroke=0, fill=1)
    c.setFillColor(INK); c.setFont('S', 10.5)
    c.drawString(M + 12, y - 12, '想寫得更完整？萬一手冊以一問一答帶你整理銀行、保險、醫療意願和家人聯絡，')
    c.drawString(M + 12, y - 29, '資料只保存在你自己的裝置。第一部分免費：' + SITE)
    c.linkURL(LINK, (M, y - 44, W - M, y + 6), relative=0)
    footer(c, 2)


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    c = canvas.Canvas(OUT, pagesize=A4)
    c.setTitle('家人離世後：首 30 日手續清單｜萬一手冊'); c.setAuthor('萬一手冊')
    page1(c); c.showPage(); page2(c); c.showPage(); c.save()
    print(OUT)


if __name__ == '__main__':
    main()
