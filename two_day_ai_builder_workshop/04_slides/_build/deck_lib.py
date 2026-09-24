# -*- coding: utf-8 -*-
"""共用版型函式庫 — AI Builder 兩日工作坊
沿用 sunny_ppt_參考.pptx 的視覺語言：
  20 x 11.25 吋、米色紙紋背景、黑字、頁尾金句帶、右下頁碼
"""
import copy
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ---------- 設計 token ----------
W, H = 20.0, 11.25
BG = "bg_final.jpg"

INK      = RGBColor(0x00, 0x00, 0x00)   # 主文字
INK2     = RGBColor(0x2B, 0x2B, 0x2B)   # 內文
MUTED    = RGBColor(0x54, 0x54, 0x54)   # 次要
FAINT    = RGBColor(0xB4, 0xB4, 0xB4)   # 出處／頁碼
CARD     = RGBColor(0xEA, 0xE1, 0xD2)   # 卡片底
CARD2    = RGBColor(0xE0, 0xD5, 0xC2)   # 卡片底（強調）
GHOST    = RGBColor(0xE5, 0xDD, 0xD1)   # 巨大幽靈數字
PAPER    = RGBColor(0xF6, 0xF1, 0xEB)   # 背景紙色
WHITE    = RGBColor(0xFF, 0xFF, 0xFF)
PEND     = RGBColor(0xC8, 0x8A, 0x2E)   # 待決策標記

# ★ 重點色（赭紅）— 全案唯一強調色，控制在 5-10% 視覺重量
ACC      = RGBColor(0xB5, 0x46, 0x2F)   # 主重點色：關鍵字、大數字、時間 chip
ACC_D    = RGBColor(0x8F, 0x35, 0x22)   # 深一階：小字內文用，確保對比
ACC_SOFT = RGBColor(0xF0, 0xDC, 0xD2)   # 淺底：重點卡片底色
ACC_GHST = RGBColor(0xE8, 0xD2, 0xC8)   # 極淺：巨大幽靈數字

FONT   = "Microsoft JhengHei"
FONTB  = "Microsoft JhengHei"
FONTN  = "Arial Black"        # 章節大數字

LEFT   = 1.12
RIGHT  = 18.88
TITLE_Y = 1.70
QUOTE_Y = 9.72
RULE_T, RULE_B = 9.63, 10.21

TOTAL_GATES = 13


# ---------- 低階工具 ----------
def _set_font(run, name=FONT, size=18, bold=False, color=INK2, italic=False):
    f = run.font
    f.name = name
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    f.color.rgb = color
    # 中文字型必須同時設 ea，否則 PowerPoint 會用預設中文字型
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        e = rPr.find(qn(tag))
        if e is None:
            e = rPr.makeelement(qn(tag), {})
            rPr.append(e)
        e.set("typeface", name)


def tb(slide, x, y, w, h, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    tf.paragraphs[0].alignment = align
    return box, tf


def mark(tf, text, size=18, color=INK2, first=False, space_after=6, line=1.35,
         name=FONT, align=None):
    """依前綴自動上色：** 粗黑 ／ @@ 粗重點色 ／ 其餘一般"""
    if text.startswith("@@"):
        return para(tf, text[2:].rstrip("@*"), size=size, bold=True, color=ACC, name=name,
                    first=first, space_after=space_after, line=line, align=align)
    if text.startswith("**"):
        return para(tf, text[2:].rstrip("*"), size=size, bold=True, color=INK, name=name,
                    first=first, space_after=space_after, line=line, align=align)
    return para(tf, text, size=size, color=color, name=name,
                first=first, space_after=space_after, line=line, align=align)


def para(tf, text, size=18, bold=False, color=INK2, name=FONT, space_before=0,
         space_after=6, align=None, line=1.35, first=False, italic=False):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    if align is not None:
        p.alignment = align
    p.space_before = Pt(space_before)
    p.space_after = Pt(space_after)
    p.line_spacing = line
    r = p.add_run()
    r.text = text
    _set_font(r, name, size, bold, color, italic)
    return p


def rich(tf, chunks, size=18, color=INK2, name=FONT, space_before=0, space_after=6,
         align=None, line=1.35, first=False):
    """chunks = [(文字, 是否粗體), ...] 同一段落內混排"""
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    if align is not None:
        p.alignment = align
    p.space_before = Pt(space_before)
    p.space_after = Pt(space_after)
    p.line_spacing = line
    for txt, bold in chunks:
        r = p.add_run()
        r.text = txt
        if bold == "acc":
            _set_font(r, name, size, True, ACC)
        else:
            _set_font(r, name, size, bold, INK if bold else color)
    return p


def _no_shadow(shape):
    """python-pptx 的 shadow.inherit=False 在部分渲染器無效，直接塞空 effectLst"""
    spPr = shape._element.spPr
    old = spPr.find(qn('a:effectLst'))
    if old is not None:
        spPr.remove(old)
    spPr.append(spPr.makeelement(qn('a:effectLst'), {}))


def rect(slide, x, y, w, h, fill=CARD, line=None, shape=MSO_SHAPE.RECTANGLE, radius=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(1)
    _no_shadow(s)
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    tf = s.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    return s


def hline(slide, x, y, w, color=INK, pt=0.75):
    from pptx.enum.shapes import MSO_CONNECTOR
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,
                                   Inches(x), Inches(y), Inches(x + w), Inches(y))
    c.line.color.rgb = color
    c.line.width = Pt(pt)
    _no_shadow(c)
    return c


# ---------- 頁面骨架 ----------
class Deck:
    def __init__(self, path_bg=BG):
        self.prs = Presentation()
        self.prs.slide_width = Inches(W)
        self.prs.slide_height = Inches(H)
        self.blank = self.prs.slide_layouts[6]
        self.bg = path_bg
        self.n = 0

    def page(self, gate=None, gate_label=None):
        """新增一頁：背景 + 頁碼（+ 進度條）"""
        s = self.prs.slides.add_slide(self.blank)
        s.shapes.add_picture(self.bg, 0, 0, Inches(W), Inches(H))
        self.n += 1
        b, tf = tb(s, RIGHT - 1.3, 10.07, 1.3, 0.3, align=PP_ALIGN.RIGHT)
        para(tf, f"Page {self.n}", size=10, color=FAINT, first=True, space_after=0)
        if gate is not None:
            self.progress(s, gate, gate_label)
        return s

    def progress(self, s, gate, label):
        """T11 頁眉進度條：13 關"""
        b, tf = tb(s, 12.0, 0.42, 6.88, 0.3, align=PP_ALIGN.RIGHT)
        head, _, tail = label.partition(" / ")
        rich(tf, [(head, "acc"), (" / " + tail, False)], size=10, color=FAINT,
             align=PP_ALIGN.RIGHT, first=True, space_after=0)
        cw, gap, h = 0.28, 0.05, 0.09
        total_w = TOTAL_GATES * cw + (TOTAL_GATES - 1) * gap
        x0 = RIGHT - total_w
        for i in range(TOTAL_GATES):
            if i == gate - 1:
                c = ACC                                  # 當前這一關
            elif i < gate - 1:
                c = INK                                  # 已完成
            else:
                c = RGBColor(0xDD, 0xD6, 0xCC)           # 未到
            rect(s, x0 + i * (cw + gap), 0.79, cw, h + (0.05 if i == gate - 1 else 0), c)

    def save(self, path):
        self.prs.save(path)
        return path


# ---------- 版型 ----------
def title(s, text, y=TITLE_Y, size=40, w=13.0, color=INK, x=LEFT, align=PP_ALIGN.LEFT):
    b, tf = tb(s, x, y, w, 1.9, align=align)
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        para(tf, ln, size=size, bold=True, color=color, name=FONTB,
             first=(i == 0), space_after=2, line=1.22, align=align)
    return b


def footer(s, text, color=MUTED, rules=True):
    """頁尾金句帶（含上下兩條細線，沿用參考模板）"""
    if rules:
        hline(s, -0.64, RULE_T, 20.64, color=INK, pt=0.6)
        hline(s, -0.64, RULE_B, 20.64, color=INK, pt=0.6)
    b, tf = tb(s, 5.02, QUOTE_Y, 9.95, 0.42, align=PP_ALIGN.CENTER)
    para(tf, text, size=15, color=color, align=PP_ALIGN.CENTER, first=True, space_after=0)
    return b


def source(s, text, x=LEFT, y=8.95, w=10.0):
    b, tf = tb(s, x, y, w, 0.3)
    para(tf, text, size=11, color=FAINT, first=True, space_after=0)
    return b


def pending(s, code, note, x=LEFT, y=8.62, w=17.76):
    """待決策標記條"""
    r = rect(s, x, y, w, 0.52, fill=RGBColor(0xF2, 0xE6, 0xCE))
    tfr = r.text_frame
    tfr.margin_left = Inches(0.22)
    tfr.vertical_anchor = MSO_ANCHOR.MIDDLE
    rich(tfr, [(f"待決策 {code}　", True), (note, False)],
         size=13, color=RGBColor(0x7A, 0x55, 0x14), first=True, space_after=0)
    return r


def section(s, num, name, tagline, items, footer_text="桑尼資料科學"):
    """T4 章節扉頁：左三項 + 右章節名 + 巨大幽靈數字"""
    b, tf = tb(s, 12.6, 0.55, 6.3, 3.6, align=PP_ALIGN.RIGHT)
    para(tf, num, size=150, bold=True, color=ACC_GHST, name=FONTN,
         first=True, space_after=0, line=1.0, align=PP_ALIGN.RIGHT)
    ys = [1.35, 4.55, 7.75]
    for i, (idx, txt) in enumerate(items):
        b1, t1 = tb(s, LEFT, ys[i], 0.7, 0.4)
        para(t1, idx, size=16, bold=True, color=ACC, name=FONTN, first=True, space_after=0)
        b2, t2 = tb(s, LEFT + 0.82, ys[i] - 0.04, 5.0, 2.4)
        para(t2, txt, size=19, color=INK2, first=True, space_after=0, line=1.45)
    b3, t3 = tb(s, 11.0, 4.30, 7.88, 1.2)
    para(t3, name, size=44, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b4, t4 = tb(s, 11.0, 5.75, 6.6, 1.6)
    para(t4, tagline, size=17, color=MUTED, first=True, space_after=0, line=1.5)
    b5, t5 = tb(s, 13.5, 9.72, 5.38, 0.4, align=PP_ALIGN.RIGHT)
    para(t5, footer_text, size=13, color=FAINT, align=PP_ALIGN.RIGHT, first=True, space_after=0)


def bigquote(s, lines, sizes=None, sub=None):
    """T5 金句全屏"""
    n = len(lines)
    sizes = sizes or [54] * n
    total_h = sum(sizes) / 72 * 1.35
    y = (H - total_h) / 2 - 0.6
    b, tf = tb(s, 2.0, y, 16.0, total_h + 1.2, align=PP_ALIGN.CENTER)
    for i, ln in enumerate(lines):
        para(tf, ln, size=sizes[i], bold=True, color=INK, name=FONTB,
             align=PP_ALIGN.CENTER, first=(i == 0), space_after=8, line=1.3)
    if sub:
        b2, t2 = tb(s, 3.0, y + total_h + 1.0, 14.0, 0.6, align=PP_ALIGN.CENTER)
        para(t2, sub, size=18, color=MUTED, align=PP_ALIGN.CENTER, first=True, space_after=0)


def cards(s, items, y=3.5, h=4.6, x0=LEFT, total_w=17.76, gap=0.40, num_style=True,
          title_size=22, body_size=15):
    """T7 卡片橫列。items = [(標題, [內文行]), ...]"""
    k = len(items)
    cw = (total_w - gap * (k - 1)) / k
    for i, (ttl, lines) in enumerate(items):
        x = x0 + i * (cw + gap)
        rect(s, x, y, cw, h, fill=CARD)
        if num_style:
            bn, tn = tb(s, x + 0.45, y + 0.42, 1.2, 0.5)
            para(tn, f"{i+1:02d}", size=17, bold=True, color=MUTED, name=FONTN,
                 first=True, space_after=0)
        b, tf = tb(s, x + 0.45, y + (1.05 if num_style else 0.5), cw - 0.9, 0.9)
        for j, ln in enumerate(ttl.split("\n")):
            para(tf, ln, size=title_size, bold=True, color=INK, name=FONTB,
                 first=(j == 0), space_after=2, line=1.25)
        b2, tf2 = tb(s, x + 0.45, y + (2.15 if num_style else 1.62), cw - 0.9, h - 2.6)
        for j, ln in enumerate(lines):
            mark(tf2, ln, size=body_size, first=(j == 0), space_after=7, line=1.5)


def twocol(s, left_lines, right_lines, y=3.4, lx=LEFT, lw=8.3, rx=10.6, rw=8.28,
           size=17, head_l=None, head_r=None):
    """T6 雙欄"""
    ly = ry = y
    if head_l or head_r:
        if head_l:
            b, tf = tb(s, lx, y, lw, 0.6)
            para(tf, head_l, size=23, bold=True, color=INK, name=FONTB, first=True, space_after=0)
        if head_r:
            b, tf = tb(s, rx, y, rw, 0.6)
            para(tf, head_r, size=23, bold=True, color=INK, name=FONTB, first=True, space_after=0)
        ly = ry = y + 0.95
    b, tf = tb(s, lx, ly, lw, 5.0)
    for j, ln in enumerate(left_lines):
        mark(tf, ln, size=size, first=(j == 0), space_after=10, line=1.5)
    b, tf = tb(s, rx, ry, rw, 5.0)
    for j, ln in enumerate(right_lines):
        mark(tf, ln, size=size, first=(j == 0), space_after=10, line=1.5)


def table(s, headers, rows, y=3.3, x=LEFT, w=17.76, col_w=None, size=16, row_h=0.78,
          head_h=0.62):
    """簡易表格（用色塊 + 文字排，避免 PowerPoint 表格樣式干擾）"""
    k = len(headers)
    col_w = col_w or [w / k] * k
    xs, acc = [], x
    for cw in col_w:
        xs.append(acc); acc += cw
    rect(s, x, y, w, head_h, fill=CARD2)
    for i, htxt in enumerate(headers):
        b, tf = tb(s, xs[i] + 0.28, y + 0.14, col_w[i] - 0.5, head_h)
        para(tf, htxt, size=size, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    yy = y + head_h
    for ri, row in enumerate(rows):
        if ri % 2 == 0:
            rect(s, x, yy, w, row_h, fill=RGBColor(0xEF, 0xE9, 0xDE))
        for ci, cell in enumerate(row):
            b, tf = tb(s, xs[ci] + 0.28, yy + 0.10, col_w[ci] - 0.5, row_h,
                       anchor=MSO_ANCHOR.TOP)
            mark(tf, cell, size=size - 1, first=True, space_after=0, line=1.35)
        yy += row_h
    return yy


def practice(s, unit, name, minutes, steps, checks, rescue, note=None):
    """T10 實作卡"""
    x, y, w = LEFT, 2.35, 17.76
    h = max(5.95, 2.62 + len(steps) * 0.46 + 1.35)
    rect(s, x, y, w, h, fill=CARD)
    # 標題列
    b, tf = tb(s, x + 0.6, y + 0.45, 12.0, 0.9)
    rich(tf, [(f"{unit}｜", "acc"), (name, True)], size=30, first=True, space_after=0)
    chip = rect(s, x + w - 3.1, y + 0.42, 2.5, 0.78, fill=ACC)
    ctf = chip.text_frame
    ctf.vertical_anchor = MSO_ANCHOR.MIDDLE
    para(ctf, f"{minutes} min", size=22, bold=True, color=WHITE, name=FONTB,
         align=PP_ALIGN.CENTER, first=True, space_after=0)
    hline(s, x + 0.6, y + 1.62, w - 1.2, color=RGBColor(0xC9, 0xBD, 0xA8), pt=0.75)
    # 左：步驟
    b, tf = tb(s, x + 0.6, y + 1.92, 9.9, 0.5)
    para(tf, "步驟", size=20, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, x + 0.6, y + 2.62, 9.9, 3.4)
    for j, (stxt, smin) in enumerate(steps):
        rich(tf, [(f"{j+1}. ", True), (stxt, False), (f"　{smin}", True)],
             size=16, first=(j == 0), space_after=9, line=1.45)
    # 右：驗收
    b, tf = tb(s, x + 11.2, y + 1.92, 5.9, 0.5)
    para(tf, "驗收（助教逐項打勾）", size=20, bold=True, color=INK, name=FONTB,
         first=True, space_after=0)
    b, tf = tb(s, x + 11.2, y + 2.62, 5.9, 3.4)
    for j, c in enumerate(checks):
        para(tf, "□  " + c, size=16, color=INK2, first=(j == 0), space_after=10, line=1.45)
    # 底：救援
    hline(s, x + 0.6, y + h - 1.05, w - 1.2, color=RGBColor(0xC9, 0xBD, 0xA8), pt=0.75)
    b, tf = tb(s, x + 0.6, y + h - 0.82, w - 1.2, 0.6)
    rich(tf, [("卡住了？　", "acc"), (rescue, False)], size=16, first=True, space_after=0)
    if note:
        b, tf = tb(s, x, y + h + 0.18, w, 0.4)
        para(tf, note, size=14, color=MUTED, first=True, space_after=0)


def stat(s, big, unit_txt, lines, src=None, big_size=110, y0=3.30):
    """T9 數據頁：左大數字，右說明"""
    b, tf = tb(s, LEFT, y0, 7.6, 2.6)
    para(tf, big, size=big_size, bold=True, color=ACC, name=FONTN,
         first=True, space_after=0, line=1.0)
    if unit_txt:
        b, tf = tb(s, LEFT, y0 + 2.40, 7.6, 1.6)
        para(tf, unit_txt, size=24, bold=True, color=INK, name=FONTB,
             first=True, space_after=0, line=1.35)
    b, tf = tb(s, 10.0, y0 + 0.05, 8.88, 5.0)
    for j, ln in enumerate(lines):
        mark(tf, ln, size=17, first=(j == 0), space_after=11, line=1.55)
    if src:
        source(s, src, x=10.0, y=8.70, w=8.88)


# ══════════ Day2 專用：repo / code 導向版型 ══════════
MONO   = "Consolas"
TERM   = RGBColor(0x26, 0x24, 0x22)   # 終端機底
TERM_T = RGBColor(0xE4, 0xDB, 0xCC)   # 終端機文字
TERM_D = RGBColor(0x8C, 0x85, 0x7A)   # 終端機註解／次要
TERM_A = RGBColor(0xE8, 0x8A, 0x6A)   # 終端機重點（亮赭）
OK     = RGBColor(0x5E, 0x7A, 0x4E)   # 通過綠


def fit(nlines, avail_in, size, line=1.42, gap_pt=3, floor=8, safety=0.88):
    """依可用高度自動縮字級，避免溢出容器。
    每行高 = size*line + gap_pt（gap 是常數，不隨字級縮放），
    所以要直接解方程式，不能用等比例縮——等比例會算不夠小。"""
    if nlines <= 0:
        return size
    target = (avail_in * 72.0 / nlines - gap_pt) / line
    return max(floor, min(size, target * safety))


def term(slide, x, y, w, h, lines, size=15, pad=0.40, title=None):
    """終端機／檔案內容黑塊。
    lines 每項可為字串，或 (文字, 樣式) —— 樣式：
      'a' 重點色 ／ 'd' 次要灰 ／ 'ok' 綠 ／ 其餘為一般"""
    rect(slide, x, y, w, h, fill=TERM)
    ty = y + pad
    if title:
        b, tf = tb(slide, x + pad, ty, w - pad * 2, 0.34)
        para(tf, title, size=12, bold=True, color=TERM_D, name=MONO,
             first=True, space_after=0)
        ty += 0.52
    avail = h - (ty - y) - pad * 1.7
    size = fit(len(lines), avail, size)
    b, tf = tb(slide, x + pad, ty, w - pad * 2, avail)
    for j, ln in enumerate(lines):
        txt, st = (ln, "") if isinstance(ln, str) else ln
        col = {"a": TERM_A, "d": TERM_D, "ok": RGBColor(0x9A, 0xC0, 0x84)}.get(st, TERM_T)
        para(tf, txt, size=size, bold=(st == "a"), color=col, name=MONO,
             first=(j == 0), space_after=3, line=1.42)
    return ty


def cmdcard(s, cmds, expect, checks, stuck=None, y=3.25, h=5.45,
            lw=10.4, cmd_title="終端機", exp_title="你應看到"):
    """T13 指令卡：左終端機指令、右預期輸出 + 通過條件、底部卡住就貼"""
    rw = 17.76 - lw - 0.44
    rx = LEFT + lw + 0.44
    term(s, LEFT, y, lw, h, cmds, size=16, title=cmd_title)
    # 兩欄各自算出「需要多高」，再等比縮到可用高度——任一欄都不會被餓死
    ne, nc = len(expect), len(checks)
    need_e = ne * (15 * 1.4 + 5) / 72.0 + 1.05
    need_c = nc * (15 * 1.4 + 6) / 72.0 + 1.00
    scale = min(1.0, (h - 0.26) / (need_e + need_c))
    eh = need_e * scale
    rect(s, rx, y, rw, eh, fill=CARD)
    b, tf = tb(s, rx + 0.42, y + 0.30, rw - 0.84, 0.35)
    para(tf, exp_title, size=14, bold=True, color=MUTED, name=FONTB, first=True, space_after=0)
    av = eh - 1.05
    es = fit(len(expect), av, 15, line=1.4, gap_pt=5)
    b, tf = tb(s, rx + 0.42, y + 0.80, rw - 0.84, av)
    for j, ln in enumerate(expect):
        txt, st = (ln, "") if isinstance(ln, str) else ln
        para(tf, txt, size=es, bold=(st == "a"), color=ACC if st == "a" else INK2,
             name=MONO if st != "n" else FONT, first=(j == 0), space_after=5, line=1.4)
    ch_y = y + eh + 0.26
    ch_h = need_c * scale
    rect(s, rx, ch_y, rw, ch_h, fill=ACC_SOFT)
    b, tf = tb(s, rx + 0.42, ch_y + 0.28, rw - 0.84, 0.35)
    para(tf, "通過", size=14, bold=True, color=ACC, name=FONTB, first=True, space_after=0)
    av2 = ch_h - 1.0
    cs = fit(len(checks), av2, 15, line=1.4, gap_pt=6)
    b, tf = tb(s, rx + 0.42, ch_y + 0.78, rw - 0.84, av2)
    for j, c in enumerate(checks):
        para(tf, "□  " + c, size=cs, color=INK2, first=(j == 0), space_after=6, line=1.4)
    if stuck:
        r = rect(s, LEFT, y + h + 0.24, 17.76, 0.62, fill=CARD2)
        rtf = r.text_frame
        rtf.margin_left = Inches(0.42)
        rtf.vertical_anchor = MSO_ANCHOR.MIDDLE
        rich(rtf, [("卡住就貼　", "acc"), (stuck, False)], size=15, first=True, space_after=0)


def tree(s, lines, notes=None, y=3.25, h=5.5, lw=9.2, size=15, title=None):
    """T14 檔案樹：左樹狀圖（重點行上色）、右說明卡"""
    term(s, LEFT, y, lw, h, lines, size=size, title=title)
    if not notes:
        return
    rx = LEFT + lw + 0.44
    rw = 17.76 - lw - 0.44
    ch = (h - 0.28 * (len(notes) - 1)) / len(notes)
    for i, (a, b_) in enumerate(notes):
        yy = y + i * (ch + 0.28)
        rect(s, rx, yy, rw, ch, fill=ACC_SOFT if i == 0 else CARD)
        b, tf = tb(s, rx + 0.42, yy + 0.30, rw - 0.84, 0.5)
        para(tf, a, size=19, bold=True, color=ACC if i == 0 else INK, name=FONTB,
             first=True, space_after=0)
        av = ch - 1.15
        ls = b_.split("\n")
        ns = fit(len(ls), av, 15, line=1.42, gap_pt=3)
        b, tf = tb(s, rx + 0.42, yy + 0.92, rw - 0.84, av)
        for j, ln in enumerate(ls):
            mark(tf, ln, size=ns, first=(j == 0), space_after=3, line=1.42)


def codepanel(s, lines, notes, y=3.25, h=5.5, lw=9.6, size=13, title=None):
    """T15 檔案剖析：左真實檔案內容、右逐點註解"""
    term(s, LEFT, y, lw, h, lines, size=size, title=title)
    rx = LEFT + lw + 0.44
    rw = 17.76 - lw - 0.44
    ch = (h - 0.26 * (len(notes) - 1)) / len(notes)
    for i, (a, b_) in enumerate(notes):
        yy = y + i * (ch + 0.26)
        rect(s, rx, yy, rw, ch, fill=CARD)
        b, tf = tb(s, rx + 0.40, yy + 0.26, rw - 0.80, 0.5)
        para(tf, a, size=18, bold=True, color=INK, name=FONTB, first=True, space_after=0)
        av = ch - 1.05
        ls = b_.split("\n")
        ns = fit(len(ls), av, 15, line=1.42, gap_pt=3)
        b, tf = tb(s, rx + 0.40, yy + 0.84, rw - 0.80, av)
        for j, ln in enumerate(ls):
            mark(tf, ln, size=ns, first=(j == 0), space_after=3, line=1.42)
