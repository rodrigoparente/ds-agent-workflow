#!/usr/bin/env python3
"""Build an All-Light Swiss Minimal executive deck from a JSON spec.

Supports optional top-level ``"theme": "framed"`` for a deep-navy cover,
section dividers, and closing slide.

Usage:
  uv run --no-sync python .agents/skills/presentation/scripts/deck.py \
    docs/presentations/json/<name>.json [out.pptx]
Requires `python-pptx` (installed via `uv sync --extra docs`).

The look lives here and nowhere else, so every deck looks the same.
"""

import json
import re
import sys
from pathlib import Path

try:
    from lxml import etree
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
    from pptx.oxml.ns import qn
    from pptx.util import Inches, Pt
except ImportError:
    if __name__ == "__main__":
        sys.exit(
            "python-pptx is not installed. Run `uv sync --extra docs` first, then run "
            "`uv run --no-sync python .agents/skills/presentation/scripts/deck.py ...`."
        )
    raise

# --- Look ---
FONT = "Inter"
CODE_FONT = "JetBrains Mono"

(
    CANVAS,
    SURFACE,
    SURFACE_ALT,
    INK,
    TEXT,
    MUTED,
    SUBTLE,
    BORDER,
    BORDER_STRONG,
    ACCENT,
    ACCENT_DARK,
    ACCENT_SOFT,
    ACCENT_BORDER,
    WHITE,
) = (
    RGBColor.from_string(c)
    for c in (
        "F8FAFC",
        "FFFFFF",
        "F1F5F9",
        "0F172A",
        "334155",
        "64748B",
        "94A3B8",
        "E2E8F0",
        "CBD5E1",
        "2563EB",
        "1D4ED8",
        "EFF6FF",
        "BFDBFE",
        "FFFFFF",
    )
)

DARK_BG, DARK_PANEL, DARK_LINE, DARK_ACCENT, DARK_MUTED = (
    RGBColor.from_string(c) for c in ("0F172A", "1E293B", "334155", "3B82F6", "94A3B8")
)

PILL_TONES = {
    name: tuple(RGBColor.from_string(c) for c in cols)
    for name, cols in {
        "info": ("EFF6FF", "1D4ED8", "BFDBFE"),
        "pos": ("ECFDF5", "047857", "A7F3D0"),
        "ok": ("ECFDF5", "047857", "A7F3D0"),
        "warn": ("FFFBEB", "B45309", "FDE68A"),
        "neg": ("FEF2F2", "B91C1C", "FECACA"),
        "risk": ("FEF2F2", "B91C1C", "FECACA"),
        "neutral": ("F1F5F9", "475569", "E2E8F0"),
    }.items()
}

CODE_BG, CODE_BORDER, CODE_FG, CODE_NUM = (
    RGBColor.from_string(c) for c in ("0F172A", "334155", "E2E8F0", "64748B")
)
CODE_TONES = {
    name: tuple(RGBColor.from_string(c) for c in cols)
    for name, cols in {
        "info": ("3B82F6", "172554", "93C5FD", "1E3A8A", "BFDBFE"),
        "bug": ("F43F5E", "4C0519", "FDA4AF", "881337", "FECDD3"),
        "fix": ("10B981", "064E3B", "6EE7B7", "065F46", "A7F3D0"),
    }.items()
}

FRAME_PALETTE = {
    False: {
        "bg": CANVAS,
        "panel": SURFACE_ALT,
        "line": BORDER_STRONG,
        "card": SURFACE,
        "card_border": BORDER,
        "soft": ACCENT_SOFT,
        "soft_border": ACCENT_BORDER,
        "title": INK,
        "sub": TEXT,
        "section_sub": MUTED,
        "accent": ACCENT,
        "meta": MUTED,
        "meta_bold": INK,
        "code": ACCENT_DARK,
    },
    True: {
        "bg": DARK_BG,
        "panel": DARK_PANEL,
        "line": DARK_LINE,
        "card": DARK_BG,
        "card_border": DARK_LINE,
        "soft": CODE_TONES["info"][1],
        "soft_border": CODE_TONES["info"][3],
        "title": WHITE,
        "sub": DARK_MUTED,
        "section_sub": DARK_MUTED,
        "accent": DARK_ACCENT,
        "meta": DARK_MUTED,
        "meta_bold": WHITE,
        "code": CODE_TONES["info"][2],
    },
}

W, H = 13.333, 7.5  # 16:9, inches
LEFT, WIDTH = 0.75, 11.833  # content margins
BODY_TOP, BODY_H = 1.94, 4.72  # content area below header hairline
LEFT_, CENTER, RIGHT_ = PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.RIGHT

VALID_THEMES = {"light", "framed"}
DELTA_TONES = {"info", "pos", "neg", "neutral"}
TAG_TONES = {"info", "ok", "warn", "risk", "neutral"}
INLINE_RE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`)")
NUMERIC_RE = re.compile(r"^[+\-~$€£]?\d[\d,.\s]*(?:%|x|k|m|b|ms|s|pts?)?$", re.I)


# --- Low-level primitives ---
def _set_bg(s, color):
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = color


def _zero_margins(tf):
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0


def _tokenize_inline(value, size, color, bold, font, bold_color, code_color, rich):
    if not rich:
        return [(value, size, color, bold, font)]
    tokens = []
    for part in INLINE_RE.split(value):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            tokens.append((part[2:-2], size, bold_color or INK, True, font))
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            tokens.append(
                (part[1:-1], max(9.0, size - 1.5), code_color or ACCENT_DARK, False, CODE_FONT)
            )
        else:
            tokens.append((part, size, color, bold, font))
    return tokens or [(value, size, color, bold, font)]


def _add_runs(
    p,
    value,
    size,
    color,
    bold=False,
    font=FONT,
    tracking=None,
    bold_color=None,
    code_color=None,
    rich=True,
):
    for text, r_size, r_color, r_bold, r_font in _tokenize_inline(
        value, size, color, bold, font, bold_color, code_color, rich
    ):
        r = p.add_run()
        r.text = text
        if r_font == CODE_FONT or text != text.strip():
            r._r.t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        r.font.size = Pt(r_size)
        r.font.bold = r_bold
        r.font.name = r_font
        r.font.color.rgb = r_color
        if tracking is not None:
            r._r.get_or_add_rPr().set("spc", str(int(round(tracking * 100))))


def fill_text(
    tf,
    value,
    size,
    color=TEXT,
    bold=False,
    align=LEFT_,
    font=FONT,
    line_spacing=None,
    tracking=None,
    bold_color=None,
    code_color=None,
    rich=True,
):
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    if line_spacing is not None:
        p.line_spacing = line_spacing
    _add_runs(p, value, size, color, bold, font, tracking, bold_color, code_color, rich)


def textbox(
    s,
    x,
    y,
    w,
    h,
    value,
    size=16,
    color=TEXT,
    bold=False,
    align=LEFT_,
    anchor=None,
    line_spacing=None,
    tracking=None,
    bold_color=None,
    code_color=None,
    rich=True,
):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tb.text_frame.vertical_anchor = anchor or MSO_ANCHOR.TOP
    _zero_margins(tb.text_frame)
    fill_text(
        tb.text_frame,
        value,
        size,
        color,
        bold,
        align,
        line_spacing=line_spacing,
        tracking=tracking,
        bold_color=bold_color,
        code_color=code_color,
        rich=rich,
    )
    return tb


def box(s, x, y, w, h, fill, shape=MSO_SHAPE.RECTANGLE, border=None, border_pt=0.75):
    b = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if (style := b._element.find(qn("p:style"))) is not None:
        b._element.remove(style)  # drop theme style before setting flat fills/borders
    b.fill.solid()
    b.fill.fore_color.rgb = fill
    if border is None:
        b.line.fill.background()
    else:
        b.line.color.rgb = border
        b.line.width = Pt(border_pt)
    return b


def rounded_box(s, x, y, w, h, fill, border=None, border_pt=0.75, radius=0.10):
    b = box(s, x, y, w, h, fill, MSO_SHAPE.ROUNDED_RECTANGLE, border=border, border_pt=border_pt)
    if min(w, h) > 0:
        b.adjustments[0] = min(0.5, radius / min(w, h))
    return b


def hairline(s, x, y, w, h=0.015, color=BORDER):
    return box(s, x, y, w, h, color)


def _badge(s, x, y, w, h, label, size=12, fill=ACCENT_SOFT, fg=ACCENT_DARK, border=ACCENT_BORDER):
    b = rounded_box(s, x, y, w, h, fill, border=border, border_pt=0.75, radius=0.08)
    b.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    _zero_margins(b.text_frame)
    fill_text(b.text_frame, label, size, fg, bold=True, align=CENTER, rich=False)
    return b


def _add_plain_table(s, n_rows, n_cols, x, y, w, h):
    t = s.shapes.add_table(n_rows, n_cols, Inches(x), Inches(y), Inches(w), Inches(h)).table
    t.first_row = t.horz_banding = t.vert_banding = False
    if (style_id := t._tbl.tblPr.find(qn("a:tableStyleId"))) is not None:
        t._tbl.tblPr.remove(style_id)
    return t


def pill(
    s,
    x,
    y,
    text,
    tone="info",
    size=9.5,
    h=0.30,
    max_w=2.4,
    uppercase=False,
    align="left",
    tracking=None,
    bg_override=None,
    fg_override=None,
    border_override=None,
):
    display = text.upper() if uppercase else text
    char_w = (size / 72.0) * (0.64 if uppercase else 0.56)
    w = max(0.55, min(max_w, len(display) * char_w + 0.28))
    if align == "right":
        px = x - w
    elif align == "center":
        px = x - w / 2
    else:
        px = x
    tone_bg, tone_fg, tone_border = PILL_TONES.get(tone, PILL_TONES["info"])
    b = rounded_box(
        s,
        px,
        y,
        w,
        h,
        bg_override or tone_bg,
        border=border_override if border_override is not None else tone_border,
        border_pt=0.75,
        radius=h / 2,
    )
    tf = b.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.word_wrap = w >= max_w
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = Inches(0.01)
    fill_text(
        tf,
        display,
        size,
        fg_override or tone_fg,
        bold=True,
        align=CENTER,
        tracking=tracking,
        rich=False,
    )
    return b


def _set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tc_pr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        if (old := tc_pr.find(qn(tag))) is not None:
            tc_pr.remove(old)
    # Borders (<a:ln*>) must precede <a:solidFill> in <a:tcPr> per OOXML schema
    for tag, spec in (
        ("a:lnL", left),
        ("a:lnR", right),
        ("a:lnT", top),
        ("a:lnB", bottom),
    ):
        if spec is None:
            ln = etree.SubElement(tc_pr, qn(tag), w="0")
            etree.SubElement(ln, qn("a:noFill"))
        else:
            color, width_pt = spec
            ln = etree.SubElement(tc_pr, qn(tag), w=str(int(round(width_pt * 12700))))
            etree.SubElement(
                etree.SubElement(ln, qn("a:solidFill")), qn("a:srgbClr"), val=str(color)
            )


# --- Slide framing & chrome ---
def new_slide(
    prs,
    title,
    x=LEFT,
    y=0.74,
    w=WIDTH,
    h=0.88,
    size=26,
    color=INK,
    anchor=None,
    bg=CANVAS,
    tracking=-0.25,
    line_spacing=1.12,
):
    s = prs.slides.add_slide(prs.slide_layouts[5])  # "Title Only": keeps the title in outline view
    _set_bg(s, bg)
    t = s.shapes.title
    t.left, t.top, t.width, t.height = (Inches(v) for v in (x, y, w, h))
    t.text_frame.vertical_anchor = anchor or MSO_ANCHOR.TOP
    _zero_margins(t.text_frame)
    fill_text(
        t.text_frame,
        title,
        size,
        color,
        bold=True,
        line_spacing=line_spacing,
        tracking=tracking,
        rich=False,
    )
    return s


def _add_slide_number(s, slide_num, color):
    p = textbox(s, W - 1.55, 6.94, 0.80, 0.28, "", 9.5, color, align=RIGHT_).text_frame.paragraphs[
        0
    ]
    fld = etree.SubElement(
        p._p, qn("a:fld"), id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}", type="slidenum"
    )
    rpr = etree.SubElement(fld, qn("a:rPr"), lang="en-US", sz="950", b="1")
    etree.SubElement(etree.SubElement(rpr, qn("a:solidFill")), qn("a:srgbClr"), val=str(color))
    etree.SubElement(rpr, qn("a:latin"), typeface=FONT)
    etree.SubElement(fld, qn("a:t")).text = str(slide_num)


def chrome(s, slide_num, kicker="", source="", deck_title="", header=True, dark=False):
    """Swiss header eyebrow + divider, footer source/deck title, and live slide number."""
    if header:
        if kicker:
            textbox(
                s,
                LEFT,
                0.44,
                WIDTH,
                0.26,
                kicker.upper(),
                size=9.5,
                color=ACCENT,
                bold=True,
                tracking=1.1,
                rich=False,
            )
        hairline(s, LEFT, 1.66, WIDTH, 0.015, BORDER)
        hairline(s, LEFT, 1.652, 0.52, 0.03, ACCENT)
        hairline(s, LEFT, 6.86, WIDTH, 0.012, BORDER)
        footer_text = source or deck_title
        if footer_text:
            footer_color = MUTED if source else SUBTLE
            textbox(
                s,
                LEFT,
                6.94,
                WIDTH - 1.2,
                0.28,
                footer_text,
                size=9.5,
                color=footer_color,
                rich=False,
            )
    num_color = DARK_MUTED if dark else SUBTLE
    _add_slide_number(s, slide_num, num_color)


def _add_swiss_panel(s, pal):
    """Architectural Swiss grid accent panel on the right side of cover/thanks slides."""
    px = 9.35
    pw = W - px

    box(s, px, 0, pw, H, pal["panel"])
    hairline(s, px, 0, 0.018, H, pal["line"])
    hairline(s, px + pw * 0.42, 0, 0.012, H, pal["line"])
    hairline(s, px, 2.45, pw, 0.012, pal["line"])
    hairline(s, px, 5.05, pw, 0.012, pal["line"])

    rounded_box(s, px + 0.55, 1.45, 2.85, 1.65, pal["card"], border=pal["card_border"], radius=0.08)
    rounded_box(s, px + 1.25, 3.35, 2.15, 1.40, pal["soft"], border=pal["soft_border"], radius=0.08)
    rounded_box(s, px + 0.55, 3.35, 0.52, 0.52, pal["accent"], radius=0.06)


# --- Evidence renderers ---
def bullets_list(
    s,
    items,
    x,
    y,
    w,
    size=16,
    space=14,
    h=BODY_H,
    bullet_color=ACCENT,
):
    tf = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)).text_frame
    tf.word_wrap = True
    _zero_margins(tf)
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.line_spacing = 1.32
        p.space_after = Pt(space)
        _add_runs(p, item, size, TEXT)
        ppr = p._p.get_or_add_pPr()
        ppr.set("marL", str(Inches(0.24)))
        ppr.set("indent", str(-Inches(0.24)))
        etree.SubElement(
            etree.SubElement(ppr, qn("a:buClr")), qn("a:srgbClr"), val=str(bullet_color)
        )
        etree.SubElement(ppr, qn("a:buSzPct"), val="85000")
        etree.SubElement(ppr, qn("a:buChar"), char="•")


def _takeaway_cards(s, items, x, y, w, h=BODY_H):
    """Numbered Swiss cards for standalone bullet slides (tldr, conclusion, content)."""
    n = len(items)
    gap = 0.20 if n <= 3 else 0.16
    card_h = min(1.26, (h - gap * (n - 1)) / n)
    total_h = card_h * n + gap * (n - 1)
    top_y = y + max(0.0, (h - total_h) / 2)
    text_sz = 17.5 if n <= 3 else (16.0 if n == 4 else 14.5)
    badge_sz = 0.44 if n <= 4 else 0.38

    for i, item in enumerate(items):
        cy = top_y + i * (card_h + gap)
        rounded_box(s, x, cy, w, card_h, SURFACE, border=BORDER, border_pt=0.75, radius=0.09)
        badge_y = cy + (card_h - badge_sz) / 2
        _badge(
            s,
            x + 0.28,
            badge_y,
            badge_sz,
            badge_sz,
            f"{i + 1:02d}",
            size=12 if n <= 4 else 11,
        )
        text_x = x + 0.28 + badge_sz + 0.24
        textbox(
            s,
            text_x,
            cy + 0.10,
            w - (text_x - x) - 0.30,
            card_h - 0.20,
            item,
            size=text_sz,
            color=TEXT,
            anchor=MSO_ANCHOR.MIDDLE,
            line_spacing=1.30,
        )


def bullets(s, items, x, y, w, size=16, space=14, standalone=False):
    if not items:
        return
    if standalone and 1 <= len(items) <= 5:
        _takeaway_cards(s, items, x, y, w, BODY_H)
    else:
        bullets_list(s, items, x, y, w, size=size, space=space, h=BODY_H)


def _fit_picture(s, path, x, y, w, h):
    pic = s.shapes.add_picture(str(path), Inches(x), Inches(y))
    scale = min(Inches(w) / pic.width, Inches(h) / pic.height)
    pic.width, pic.height = int(pic.width * scale), int(pic.height * scale)
    pic.left = Inches(x) + (Inches(w) - pic.width) // 2
    pic.top = Inches(y) + (Inches(h) - pic.height) // 2


def image(s, path, x, y, w, h):
    rounded_box(s, x, y, w, h, SURFACE, border=BORDER, border_pt=0.75, radius=0.10)
    pad = 0.14
    _fit_picture(s, path, x + pad, y + pad, max(0.2, w - 2 * pad), max(0.2, h - 2 * pad))


def _resolve_image(base: Path, rel: str) -> Path:
    if (direct := base / rel).exists():
        return direct
    if (cwd_path := Path(rel)).exists():
        return cwd_path
    for parent in base.parents:
        if (cand := parent / rel).exists():
            return cand
        if (parent / "pyproject.toml").exists():
            break
    return direct


def images(s, items, x, y, w, h, base):
    if not items:
        return
    gap = 0.36
    cw = (w - gap * (len(items) - 1)) / len(items)
    has_cap = any(isinstance(it, dict) and it.get("caption") for it in items)
    img_h = h - 0.44 if has_cap else h
    for i, item in enumerate(items):
        rel, cap = (item, "") if isinstance(item, str) else (item["path"], item.get("caption", ""))
        cx = x + i * (cw + gap)
        image(s, _resolve_image(base, rel), cx, y, cw, img_h)
        if cap:
            textbox(s, cx, y + img_h + 0.12, cw, 0.30, cap, size=12.5, color=MUTED, align=CENTER)


def _is_numeric_col(rows, col_idx):
    vals = [
        str(r[col_idx]).strip() for r in rows[1:] if col_idx < len(r) and str(r[col_idx]).strip()
    ]
    return bool(vals) and all(NUMERIC_RE.match(v) for v in vals)


def _table_col_widths(rows, n_cols, total_w):
    lens = []
    for j in range(n_cols):
        max_len = max((len(str(r[j])) for r in rows if j < len(r)), default=4)
        lens.append(max(max_len, 4) + 3)
    raw = [total_w * (ln / sum(lens)) for ln in lens]
    lo, hi = 0.15 * total_w, 0.42 * total_w
    clamped = [min(hi, max(lo, w)) for w in raw]
    factor = total_w / sum(clamped)
    return [w * factor for w in clamped]


def _style_table_cell(c, value, is_header, is_first_col, align):
    is_gain = not is_header and not is_first_col and str(value).strip().startswith("+")
    has_md = "**" in str(value) or "`" in str(value)
    bg = SURFACE_ALT if is_header else SURFACE
    top_b = (BORDER, 0.75) if is_header else None
    bot_b = (BORDER_STRONG, 1.5) if is_header else (BORDER, 0.75)
    _set_cell_borders(c, top=top_b, bottom=bot_b, left=None, right=None)
    c.fill.solid()
    c.fill.fore_color.rgb = bg
    c.vertical_anchor = MSO_ANCHOR.MIDDLE
    c.margin_left = c.margin_right = Inches(0.16)
    c.margin_top = c.margin_bottom = Inches(0.10)

    if is_header:
        fill_text(
            c.text_frame,
            str(value).upper(),
            10.5,
            MUTED,
            bold=True,
            align=align,
            tracking=0.8,
            rich=False,
        )
        return
    color = ACCENT_DARK if (is_gain and not has_md) else (INK if is_first_col else TEXT)
    bold = is_first_col or (is_gain and not has_md)
    fill_text(c.text_frame, str(value), 14.5, color, bold=bold, align=align)


def table(s, rows, x, y, w):
    if not rows or not rows[0]:
        return
    n_rows, n_cols = len(rows), max(len(r) for r in rows)
    hdr_h = 0.52
    body_row_h = min(0.76, (BODY_H - hdr_h) / max(1, n_rows - 1))
    total_h = hdr_h + body_row_h * max(0, n_rows - 1)
    top_y = y + max(0.0, (BODY_H - total_h) / 2 - 0.12)

    t = _add_plain_table(s, n_rows, n_cols, x, top_y, w, total_h)

    for j, cw in enumerate(_table_col_widths(rows, n_cols, w)):
        t.columns[j].width = Inches(cw)
    col_aligns = [
        LEFT_ if (j == 0 or not _is_numeric_col(rows, j)) else RIGHT_ for j in range(n_cols)
    ]

    for i, row in enumerate(rows):
        t.rows[i].height = Inches(hdr_h if i == 0 else body_row_h)
        for j, value in enumerate(row):
            _style_table_cell(t.cell(i, j), value, i == 0, j == 0, col_aligns[j])


def flow(s, steps, x, y, w):
    if not steps:
        return
    n = len(steps)
    gap = 0.40
    sw = (w - gap * (n - 1)) / n
    cy, ch = y + 0.35, 3.85
    pad = 0.22
    title_sz = 17.0 if n <= 4 else 15.0
    body_sz = 14.0 if n <= 4 else 13.0

    for i, step in enumerate(steps):
        sx = x + i * (sw + gap)
        is_last = i == n - 1
        if i < n - 1:
            conn_x = sx + sw
            hairline(s, conn_x + 0.05, cy + 0.47, gap - 0.10, 0.015, BORDER_STRONG)
            textbox(
                s,
                conn_x,
                cy + 0.28,
                gap,
                0.38,
                "→",
                14,
                ACCENT,
                bold=True,
                align=CENTER,
                anchor=MSO_ANCHOR.MIDDLE,
                rich=False,
            )

        rounded_box(s, sx, cy, sw, ch, SURFACE, border=BORDER, border_pt=0.75, radius=0.10)
        _badge(
            s,
            sx + pad,
            cy + 0.26,
            0.44,
            0.44,
            f"{i + 1:02d}",
            fill=ACCENT if is_last else ACCENT_SOFT,
            fg=WHITE if is_last else ACCENT_DARK,
            border=ACCENT if is_last else ACCENT_BORDER,
        )

        textbox(
            s,
            sx + pad,
            cy + 0.88,
            sw - 2 * pad,
            0.55,
            step["label"],
            size=title_sz,
            color=INK,
            bold=True,
            line_spacing=1.18,
            rich=False,
        )
        hairline(s, sx + pad, cy + 1.54, 0.38, 0.025, ACCENT if is_last else BORDER_STRONG)
        textbox(
            s,
            sx + pad,
            cy + 1.74,
            sw - 2 * pad,
            ch - 1.98,
            step.get("text", ""),
            size=body_sz,
            color=TEXT,
            line_spacing=1.35,
        )


def _stat_val_size(val_str, count):
    base = 46 if count <= 3 else 38
    if len(val_str) > 8:
        return max(28, base - 10)
    if len(val_str) > 6:
        return max(32, base - 6)
    return base


def stats(s, items, x, y, w):
    if not items:
        return
    n = len(items)
    gap = 0.30
    cw = (w - gap * (n - 1)) / n
    cy, ch = y + 0.42, 3.65
    pad = 0.30
    has_delta = any(it.get("delta") for it in items)
    val_y = cy + (0.62 if has_delta else 0.78)
    lbl_y = cy + (1.78 if has_delta else 1.98)
    lbl_sz = 15.0 if n <= 3 else 13.5

    for i, item in enumerate(items):
        cx = x + i * (cw + gap)
        rounded_box(s, cx, cy, cw, ch, SURFACE, border=BORDER, border_pt=0.75, radius=0.10)
        rounded_box(s, cx + pad, cy + 0.30, 0.42, 0.045, ACCENT, radius=0.022)
        v_sz = _stat_val_size(str(item["value"]), n)
        textbox(
            s,
            cx + pad,
            val_y,
            cw - 2 * pad,
            1.05,
            str(item["value"]),
            size=v_sz,
            color=INK,
            bold=True,
            anchor=MSO_ANCHOR.MIDDLE,
            tracking=-0.5,
            rich=False,
        )
        textbox(
            s,
            cx + pad,
            lbl_y,
            cw - 2 * pad,
            0.88,
            item["label"],
            size=lbl_sz,
            color=TEXT,
            line_spacing=1.30,
        )
        if delta := item.get("delta"):
            pill(
                s,
                cx + pad,
                cy + ch - 0.64,
                delta,
                tone=item.get("delta_tone", "info"),
                size=10,
                h=0.34,
                max_w=cw - 2 * pad,
            )


def _compare_col_header(s, col, cx, y, cw, pad, title_sz, hi):
    sub = col.get("subtitle", "")
    if sub:
        pill(
            s,
            cx + pad,
            y + 0.26,
            sub,
            tone="info" if hi else "neutral",
            size=9.5,
            h=0.28,
            max_w=cw - 2 * pad,
        )
        title_y = y + 0.64
    else:
        if hi:
            rounded_box(s, cx + pad, y + 0.28, 0.45, 0.05, ACCENT, radius=0.025)
        title_y = y + (0.44 if hi else 0.30)

    textbox(
        s,
        cx + pad,
        title_y,
        cw - 2 * pad,
        0.54,
        col["title"],
        size=title_sz,
        color=INK,
        bold=True,
        line_spacing=1.15,
        rich=False,
    )
    div_y = title_y + 0.62
    hairline(s, cx + pad, div_y, cw - 2 * pad, 0.015, ACCENT_BORDER if hi else BORDER)
    return div_y + 0.20


def compare(s, cols, x, y, w):
    if not cols:
        return
    gap = 0.32
    cw = (w - gap * (len(cols) - 1)) / len(cols)
    title_sz, body_sz, space = (17.5, 14.0, 12) if len(cols) >= 3 else (19.5, 15.5, 14)
    pad = 0.28

    for i, col in enumerate(cols):
        cx = x + i * (cw + gap)
        hi = bool(col.get("highlight"))
        rounded_box(
            s,
            cx,
            y,
            cw,
            BODY_H,
            SURFACE,
            border=ACCENT if hi else BORDER,
            border_pt=1.5 if hi else 0.75,
            radius=0.10,
        )
        body_y = _compare_col_header(s, col, cx, y, cw, pad, title_sz, hi)
        bullets_list(
            s,
            col.get("bullets", []),
            cx + pad,
            body_y,
            cw - 2 * pad,
            size=body_sz,
            space=space,
            h=BODY_H - (body_y - y) - 0.22,
            bullet_color=ACCENT if hi else SUBTLE,
        )


def bars(s, items, x, y, w):
    if not items:
        return
    rounded_box(s, x, y, w, BODY_H, SURFACE, border=BORDER, border_pt=0.75, radius=0.10)
    pad_x, pad_y = 0.36, 0.32
    inner_x, inner_w = x + pad_x, w - 2 * pad_x
    inner_h = BODY_H - 2 * pad_y
    step = min(0.84, inner_h / len(items))
    total_h = step * len(items)
    top_y = y + pad_y + max(0.0, (inner_h - total_h) / 2)
    bh = min(0.32, step * 0.46)
    label_w, val_w = 3.25, 1.35
    track_x, track_w = inner_x + label_w + 0.24, inner_w - label_w - val_w - 0.48
    max_val = max((abs(float(it["value"])) for it in items), default=1.0) or 1.0

    for i, it in enumerate(items):
        ry = top_y + i * step + (step - bh) / 2
        hi = bool(it.get("highlight"))
        lbl_c, bar_c, val_c = (INK, ACCENT, ACCENT) if hi else (TEXT, SUBTLE, MUTED)
        textbox(
            s,
            inner_x,
            ry - 0.04,
            label_w,
            bh + 0.08,
            it["label"],
            size=14.5,
            color=lbl_c,
            bold=hi,
            align=RIGHT_,
            anchor=MSO_ANCHOR.MIDDLE,
            rich=False,
        )
        rounded_box(s, track_x, ry, track_w, bh, SURFACE_ALT, radius=bh / 2)
        bw = max(bh, track_w * abs(float(it["value"])) / max_val)
        rounded_box(s, track_x, ry, bw, bh, bar_c, radius=bh / 2)
        disp = it.get("display", str(it["value"]))
        textbox(
            s,
            track_x + track_w + 0.24,
            ry - 0.04,
            val_w,
            bh + 0.08,
            disp,
            size=14.5,
            color=val_c,
            bold=hi,
            align=LEFT_,
            anchor=MSO_ANCHOR.MIDDLE,
            rich=False,
        )


def callout(s, item, x, y, w):
    lw, lh, cy = 4.45, 4.35, y + 0.16
    rounded_box(s, x, cy, lw, lh, ACCENT_SOFT, border=ACCENT_BORDER, border_pt=1.0, radius=0.12)
    rounded_box(s, x + 0.34, cy + 0.34, 0.50, 0.05, ACCENT, radius=0.025)

    val_str = str(item["value"])
    v_size = 36 if len(val_str) > 9 else (44 if len(val_str) > 6 else 54)
    textbox(
        s,
        x + 0.34,
        cy + 0.78,
        lw - 0.68,
        1.30,
        val_str,
        size=v_size,
        color=ACCENT,
        bold=True,
        anchor=MSO_ANCHOR.MIDDLE,
        tracking=-0.6,
        rich=False,
    )
    hairline(s, x + 0.34, cy + 2.24, lw - 0.68, 0.015, ACCENT_BORDER)
    textbox(
        s,
        x + 0.34,
        cy + 2.46,
        lw - 0.68,
        1.50,
        item.get("label", ""),
        size=16,
        color=INK,
        line_spacing=1.35,
    )

    items = item.get("bullets", [])
    if not items:
        return
    rx, rw = x + lw + 0.45, w - lw - 0.45
    row_h = min(1.30, lh / len(items))
    top_y = cy + max(0.0, (lh - row_h * len(items)) / 2)
    for i, bullet in enumerate(items):
        ry = top_y + i * row_h
        rounded_box(s, rx, ry + row_h / 2 - 0.06, 0.12, 0.12, ACCENT, radius=0.03)
        textbox(
            s,
            rx + 0.30,
            ry + 0.06,
            rw - 0.30,
            row_h - 0.12,
            bullet,
            size=17,
            color=TEXT,
            anchor=MSO_ANCHOR.MIDDLE,
            line_spacing=1.32,
        )
        if i < len(items) - 1:
            hairline(s, rx, ry + row_h, rw, 0.012, BORDER)


def _render_timeline_node(s, cx, sw, ry, idx, is_done, is_active):
    node_sz = 0.48
    nx, ny = cx + sw / 2 - node_sz / 2, ry - node_sz / 2
    if is_done:
        fill, border, bd_pt, fg, label = ACCENT, None, 0, WHITE, "✓"
    elif is_active:
        fill, border, bd_pt, fg, label = SURFACE, ACCENT, 1.75, ACCENT_DARK, str(idx + 1)
    else:
        fill, border, bd_pt, fg, label = SURFACE, BORDER_STRONG, 1.25, MUTED, str(idx + 1)
    node = box(s, nx, ny, node_sz, node_sz, fill, MSO_SHAPE.OVAL, border=border, border_pt=bd_pt)
    node.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    _zero_margins(node.text_frame)
    fill_text(node.text_frame, label, 13, fg, bold=True, align=CENTER, rich=False)


def timeline(s, steps, x, y, w):
    if not steps:
        return
    n = len(steps)
    gap = 0.24
    sw = (w - gap * (n - 1)) / n
    ry = y + 0.88
    if n > 1:
        rounded_box(s, x + sw / 2, ry - 0.02, w - sw, 0.04, BORDER_STRONG, radius=0.02)
        done_count = 0
        for step in steps:
            if step.get("done"):
                done_count += 1
            else:
                break
        if done_count > 0:
            prog_w = min(w - sw, done_count * (sw + gap))
            rounded_box(s, x + sw / 2, ry - 0.02, prog_w, 0.04, ACCENT, radius=0.02)

    active_idx = next((i for i, st in enumerate(steps) if not st.get("done")), None)
    card_y, card_h = y + 1.42, BODY_H - 1.46
    title_sz = 16.0 if n <= 4 else 14.5
    text_sz = 13.5 if n <= 4 else 12.5

    for i, step in enumerate(steps):
        cx = x + i * (sw + gap)
        is_done = bool(step.get("done"))
        is_active = i == active_idx
        if phase := step.get("phase"):
            pill(
                s,
                cx + sw / 2,
                y + 0.14,
                phase,
                tone="info" if (is_done or is_active) else "neutral",
                size=9.5,
                h=0.28,
                max_w=min(sw, 1.8),
                align="center",
            )
        _render_timeline_node(s, cx, sw, ry, i, is_done, is_active)

        rounded_box(
            s,
            cx,
            card_y,
            sw,
            card_h,
            SURFACE,
            border=ACCENT if is_active else BORDER,
            border_pt=1.25 if is_active else 0.75,
            radius=0.09,
        )
        pad = 0.20
        textbox(
            s,
            cx + pad,
            card_y + 0.22,
            sw - 2 * pad,
            0.52,
            step["title"],
            size=title_sz,
            color=INK,
            bold=True,
            line_spacing=1.18,
            rich=False,
        )
        hairline(s, cx + pad, card_y + 0.84, 0.34, 0.02, ACCENT if is_active else BORDER_STRONG)
        textbox(
            s,
            cx + pad,
            card_y + 1.02,
            sw - 2 * pad,
            card_h - 1.22,
            step.get("text", ""),
            size=text_sz,
            color=TEXT,
            line_spacing=1.35,
        )


def grid(s, cards, x, y, w):
    if not cards:
        return
    cols = len(cards) if len(cards) <= 3 else (2 if len(cards) == 4 else 3)
    rows = (len(cards) + cols - 1) // cols
    gx, gy = 0.28, 0.26
    cw = (w - gx * (cols - 1)) / cols
    ch = 3.85 if rows == 1 else (BODY_H - gy * (rows - 1)) / rows
    start_y = y + (BODY_H - ch) / 2 if rows == 1 else y
    title_sz = 16.5 if cols <= 2 else 15.0
    body_sz = 13.5 if rows == 1 or cols <= 2 else 12.5
    pad = 0.26

    for i, card in enumerate(cards):
        r, c = divmod(i, cols)
        cx, cy = x + c * (cw + gx), start_y + r * (ch + gy)
        rounded_box(s, cx, cy, cw, ch, SURFACE, border=BORDER, border_pt=0.75, radius=0.10)
        if tag := card.get("tag"):
            pill(
                s,
                cx + pad,
                cy + 0.22,
                tag,
                tone=card.get("tag_tone", "info"),
                size=8.5,
                h=0.26,
                max_w=cw - 2 * pad,
                uppercase=True,
                tracking=0.6,
            )
            title_y = cy + 0.58
        else:
            rounded_box(s, cx + pad, cy + 0.24, 0.38, 0.04, ACCENT, radius=0.02)
            title_y = cy + 0.40

        textbox(
            s,
            cx + pad,
            title_y,
            cw - 2 * pad,
            0.46,
            card["title"],
            size=title_sz,
            color=INK,
            bold=True,
            line_spacing=1.15,
            rich=False,
        )
        body_y = title_y + 0.50
        textbox(
            s,
            cx + pad,
            body_y,
            cw - 2 * pad,
            cy + ch - body_y - 0.18,
            card.get("text", ""),
            size=body_sz,
            color=TEXT,
            line_spacing=1.35,
        )


def _code_lines(block):
    if "lines" in block:
        return [str(ln) for ln in block["lines"]]
    return str(block.get("snippet", "")).splitlines()


def _code_cell(cell, value, size, color, bg, bold, align, left_border=None, right_border=None):
    _set_cell_borders(cell, left=left_border, right=right_border)
    cell.fill.solid()
    cell.fill.fore_color.rgb = bg
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = cell.margin_right = Inches(0.09)
    cell.margin_top = cell.margin_bottom = Pt(1.5)
    fill_text(cell.text_frame, value, size, color, bold, align, font=CODE_FONT, rich=False)


def _render_code_header(s, block, x, y, w, tone, accent, pill_bg, pill_fg):
    title = block.get("title", "")
    if not title and tone not in {"bug", "fix"}:
        return 0.16
    hdr_h = 0.50
    box(s, x + 0.20, y + 0.20, 0.10, 0.10, accent, MSO_SHAPE.OVAL)
    if title:
        title_w = w - (1.35 if tone in {"bug", "fix"} else 0.60)
        textbox(
            s,
            x + 0.40,
            y + 0.10,
            title_w,
            0.32,
            title,
            size=12,
            color=CODE_FG,
            bold=True,
            anchor=MSO_ANCHOR.MIDDLE,
            rich=False,
        )
    if tone in {"bug", "fix"}:
        pill(
            s,
            x + w - 0.20,
            y + 0.12,
            tone.upper(),
            size=8.5,
            h=0.26,
            align="right",
            tracking=0.6,
            bg_override=pill_bg,
            fg_override=pill_fg,
            border_override=accent,
        )
    hairline(s, x + 0.02, y + hdr_h, w - 0.04, 0.012, CODE_BORDER)
    return hdr_h


def _code_block(s, block, x, y, w, h, compact=False):
    lines = _code_lines(block)
    if not lines:
        return
    tone = block.get("tone", "info")
    accent, hi_bg, hi_num, pill_bg, pill_fg = CODE_TONES.get(tone, CODE_TONES["info"])
    rounded_box(s, x, y, w, h, CODE_BG, border=CODE_BORDER, border_pt=0.75, radius=0.10)
    hdr_h = _render_code_header(s, block, x, y, w, tone, accent, pill_bg, pill_fg)

    tx, ty, tw, avail_h = x + 0.14, y + hdr_h + 0.12, w - 0.28, h - hdr_h - 0.24
    row_h = min(0.32, avail_h / len(lines))
    font_sz = 10.0 if compact or len(lines) > 10 else 11.5
    t = _add_plain_table(s, len(lines), 2, tx, ty, tw, row_h * len(lines))
    num_w = 0.50
    t.columns[0].width, t.columns[1].width = Inches(num_w), Inches(tw - num_w)

    start = int(block.get("start_line", 1))
    highlights = set(block.get("highlight", []))
    for i, line in enumerate(lines):
        line_no = start + i
        is_hi = line_no in highlights
        bg, num_fg, code_fg = (hi_bg, hi_num, WHITE) if is_hi else (CODE_BG, CODE_NUM, CODE_FG)
        t.rows[i].height = Inches(row_h)
        _code_cell(
            t.cell(i, 0),
            str(line_no),
            font_sz,
            num_fg,
            bg,
            is_hi,
            RIGHT_,
            left_border=(accent, 2.5) if is_hi else None,
            right_border=(CODE_BORDER, 0.75),
        )
        _code_cell(t.cell(i, 1), line or " ", font_sz, code_fg, bg, is_hi, LEFT_)


def code(s, spec_code, x, y, w, compact=False):
    blocks = spec_code if isinstance(spec_code, list) else [spec_code]
    if not blocks:
        return
    gap = 0.34
    cw = (w - gap * (len(blocks) - 1)) / len(blocks)
    is_compact = compact or len(blocks) > 1
    for i, block in enumerate(blocks):
        _code_block(s, block, x + i * (cw + gap), y, cw, BODY_H, compact=is_compact)


RENDERERS = {
    "image": lambda s, d, base: image(
        s, _resolve_image(base, d["image"]), LEFT, BODY_TOP, WIDTH, BODY_H
    ),
    "images": lambda s, d, base: images(s, d["images"], LEFT, BODY_TOP, WIDTH, BODY_H, base),
    "bullets": lambda s, d, _b: bullets(s, d["bullets"], LEFT, BODY_TOP, WIDTH, standalone=True),
    "table": lambda s, d, _b: table(s, d["table"], LEFT, BODY_TOP, WIDTH),
    "flow": lambda s, d, _b: flow(s, d["flow"], LEFT, BODY_TOP, WIDTH),
    "stats": lambda s, d, _b: stats(s, d["stats"], LEFT, BODY_TOP, WIDTH),
    "compare": lambda s, d, _b: compare(s, d["compare"], LEFT, BODY_TOP, WIDTH),
    "bars": lambda s, d, _b: bars(s, d["bars"], LEFT, BODY_TOP, WIDTH),
    "callout": lambda s, d, _b: callout(s, d["callout"], LEFT, BODY_TOP, WIDTH),
    "timeline": lambda s, d, _b: timeline(s, d["timeline"], LEFT, BODY_TOP, WIDTH),
    "grid": lambda s, d, _b: grid(s, d["grid"], LEFT, BODY_TOP, WIDTH),
    "code": lambda s, d, _b: code(s, d["code"], LEFT, BODY_TOP, WIDTH),
}


def evidence(s, d, base):
    if "image" in d and "bullets" in d:
        bullets(s, d["bullets"], LEFT, BODY_TOP, 4.90, size=16, space=14)
        image(s, _resolve_image(base, d["image"]), LEFT + 5.25, BODY_TOP, WIDTH - 5.25, BODY_H)
    elif "code" in d and "bullets" in d:
        code(s, d["code"], LEFT, BODY_TOP, 7.10, compact=True)
        bullets(s, d["bullets"], LEFT + 7.45, BODY_TOP, WIDTH - 7.45, size=15.5, space=14)
    else:
        for key, fn in RENDERERS.items():
            if key in d:
                fn(s, d, base)
                break


# --- Validation ---
TITLES = {"tldr": "TL;DR", "conclusion": "Conclusion", "agenda": "Agenda", "thanks": "Thank you"}
VALID_TYPES = {"tldr", "agenda", "section", "content", "conclusion", "thanks"}
SECTION_NUM_RE = re.compile(r"^(?:section\s+\d+[:.\)\-]?|\d{1,2}[:.\)])\s+", re.I)
ALLOWED_COMBOS = ({"image", "bullets"}, {"code", "bullets"})
LIMITS = {
    "stats": (4, "stats"),
    "flow": (5, "steps"),
    "compare": (3, "columns"),
    "timeline": (5, "steps"),
    "bars": (8, "bars"),
    "table": (6, "table rows"),
}


def _check_image_paths(name, d, base):
    paths = [d["image"]] if "image" in d else []
    paths += [it if isinstance(it, str) else it["path"] for it in d.get("images", [])]
    for rel in paths:
        if not _resolve_image(base, rel).exists():
            print(f"WARNING {name}: missing image {rel}")


def _check_code(name, d):
    raw = d["code"]
    blocks = raw if isinstance(raw, list) else [raw]
    if isinstance(raw, list) and not (1 <= len(raw) <= 2):
        print(f"WARNING {name}: code supports 1 or 2 blocks")
    if "bullets" in d and len(blocks) > 1:
        print(f"WARNING {name}: combine bullets with a single code block only")
    for block in blocks:
        if len(_code_lines(block)) > 14:
            print(f"WARNING {name}: code block has more than 14 lines")
        if (tone := block.get("tone")) and tone not in CODE_TONES:
            print(f"WARNING {name}: unknown code tone {tone!r}")


def _check_tones(name, d):
    for i, it in enumerate(d.get("stats", []), 1):
        if (tone := it.get("delta_tone")) and tone not in DELTA_TONES:
            print(f"WARNING {name}: stat {i} unknown delta_tone {tone!r}")
    for i, card in enumerate(d.get("grid", []), 1):
        if (tone := card.get("tag_tone")) and tone not in TAG_TONES:
            print(f"WARNING {name}: grid card {i} unknown tag_tone {tone!r}")


def _check_evidence_details(name, d):
    if "callout" in d and len(d["callout"].get("bullets", [])) > 5:
        print(f"WARNING {name}: callout has more than 5 bullets")
    for i, col in enumerate(d.get("compare", []), 1):
        if len(col.get("bullets", [])) > 5:
            print(f"WARNING {name}: compare column {i} has more than 5 bullets")
    if any(float(it["value"]) < 0 for it in d.get("bars", [])):
        print(f"WARNING {name}: negative bar value (bars plot magnitudes only)")
    if len({len(r) for r in d.get("table", [])}) > 1:
        print(f"WARNING {name}: table rows have inconsistent column counts")
    _check_tones(name, d)


def _check_layout_limits(name, d, base):
    if d.get("type") == "section" and SECTION_NUM_RE.match(d.get("title", "").strip()):
        print(
            f"WARNING {name}: section title starts with a number "
            "(deck.py auto-numbers sections and agenda)"
        )
    for key, (limit, unit) in LIMITS.items():
        if len(d.get(key, [])) > limit:
            print(f"WARNING {name}: more than {limit} {unit}")
    if "grid" in d and len(d["grid"]) not in {2, 3, 4, 6}:
        print(f"WARNING {name}: grid expects 2, 3, 4, or 6 cards")
    if "images" in d and len(d["images"]) != 2:
        print(f"WARNING {name}: images expects 2 figures (use image for 1)")
    if "code" in d:
        _check_code(name, d)
    _check_evidence_details(name, d)
    if base is not None:
        _check_image_paths(name, d, base)


def _check_slide_meta(name, d):
    if d.get("type") not in VALID_TYPES:
        print(f"WARNING {name}: unknown slide type {d.get('type')!r}")
    if not d.get("notes"):
        print(f"WARNING {name}: no presenter notes")
    if len(d.get("title", "")) > 80:
        print(f"WARNING {name}: title is long")
    if len(d.get("bullets", [])) > 5:
        print(f"WARNING {name}: more than 5 bullets")


def check(spec, base=None):
    """Warn when a slide drifts from the rules: one idea, one piece of evidence, notes."""
    if (theme := spec.get("theme")) and theme not in VALID_THEMES:
        print(f"WARNING deck: unknown theme {theme!r} (expected 'light' or 'framed')")
    if not spec.get("notes"):
        print("WARNING slide 1 (title): no presenter notes")
    slides = spec.get("slides", [])
    has_sections = any(d.get("type") == "section" for d in slides)
    for n, d in enumerate(slides, 2):
        name = f"slide {n} ({d.get('title') or d.get('type', 'unknown')})"
        _check_slide_meta(name, d)
        slide_type = d.get("type")
        if slide_type == "agenda" and not has_sections:
            print(f"WARNING {name}: agenda slide has no section slides to list")
        kinds = {k for k in RENDERERS if k in d}
        if slide_type in {"content", "tldr", "conclusion"} and not kinds:
            print(f"WARNING {name}: {slide_type} slide has no evidence")
        elif len(kinds) > 1 and kinds not in ALLOWED_COMBOS:
            print(f"WARNING {name}: more than one kind of evidence {sorted(kinds)}")
        _check_layout_limits(name, d, base)


# --- Slide types ---
def _format_meta(spec):
    author, date = spec.get("author"), spec.get("date")
    if author and date:
        return f"**{author}**  ·  {date}"
    return f"**{author}**" if author else (date or "")


def _add_title_slide(prs, spec, dark=False):
    pal = FRAME_PALETTE[dark]

    s = new_slide(
        prs,
        spec.get("title", ""),
        x=0.85,
        y=1.65,
        w=7.90,
        h=2.65,
        size=40,
        color=pal["title"],
        anchor=MSO_ANCHOR.MIDDLE,
        bg=pal["bg"],
        tracking=-0.4,
        line_spacing=1.10,
    )
    if kicker := spec.get("kicker"):
        textbox(
            s,
            0.85,
            1.28,
            7.90,
            0.28,
            kicker.upper(),
            size=10,
            color=pal["accent"],
            bold=True,
            tracking=1.1,
            rich=False,
        )
    else:
        rounded_box(s, 0.85, 1.35, 0.55, 0.045, pal["accent"], radius=0.022)

    if sub := spec.get("subtitle"):
        textbox(
            s,
            0.85,
            4.55,
            7.80,
            0.90,
            sub,
            size=19,
            color=pal["sub"],
            line_spacing=1.32,
            bold_color=pal["title"],
            code_color=pal["code"],
        )

    hairline(s, 0.85, 6.02, 7.50, 0.015, pal["line"])
    if meta := _format_meta(spec):
        textbox(
            s,
            0.85,
            6.24,
            7.50,
            0.40,
            meta,
            size=12.5,
            color=pal["meta"],
            bold_color=pal["meta_bold"],
            code_color=pal["code"],
        )
    if spec.get("notes"):
        s.notes_slide.notes_text_frame.text = spec["notes"]
    _add_swiss_panel(s, pal)


def _add_section_slide(prs, d, count, total_sections, slide_num, dark=False):
    pal = FRAME_PALETTE[dark]

    s = new_slide(
        prs,
        d.get("title", ""),
        x=4.10,
        y=2.30,
        w=8.35,
        h=1.55,
        size=38,
        color=pal["title"],
        anchor=MSO_ANCHOR.BOTTOM,
        bg=pal["bg"],
        tracking=-0.35,
        line_spacing=1.12,
    )
    if section_label := d.get("kicker", "SECTION"):
        textbox(
            s,
            0.85,
            2.22,
            2.40,
            0.26,
            section_label.upper(),
            size=9.5,
            color=pal["section_sub"],
            bold=True,
            tracking=1.2,
            rich=False,
        )
    textbox(
        s,
        0.85,
        2.48,
        2.40,
        1.15,
        f"{count:02d}",
        size=68,
        color=pal["accent"],
        bold=True,
        tracking=-0.6,
        rich=False,
    )
    if total_sections > 1:
        tick_w, tick_gap = 0.24, 0.08
        for i in range(total_sections):
            rounded_box(
                s,
                0.85 + i * (tick_w + tick_gap),
                3.72,
                tick_w,
                0.045,
                pal["accent"] if i + 1 == count else pal["line"],
                radius=0.022,
            )
    hairline(s, 3.55, 1.65, 0.015, 4.20, pal["line"])
    if sub := d.get("subtitle"):
        textbox(
            s,
            4.10,
            4.05,
            8.20,
            1.10,
            sub,
            size=19,
            color=pal["section_sub"],
            line_spacing=1.35,
            bold_color=pal["title"],
            code_color=pal["code"],
        )
    chrome(s, slide_num, header=False, dark=dark)
    return s


def _add_agenda_slide(prs, d, sections, slide_num, deck_title):
    s = new_slide(prs, d.get("title", TITLES["agenda"]))
    if sections:
        n = len(sections)
        step = min(1.08, BODY_H / n)
        top_y = BODY_TOP + max(0.0, (BODY_H - step * n) / 2)
        compact = n >= 5
        title_sz = 17.0 if compact else 20.0
        for i, (title, sub) in enumerate(sections):
            ry = top_y + i * step
            _badge(s, LEFT, ry + (step - 0.44) / 2, 0.46, 0.44, f"{i + 1:02d}")

            tx = LEFT + 0.72
            if compact:
                textbox(
                    s,
                    tx,
                    ry + 0.06,
                    5.20,
                    step - 0.12,
                    title,
                    size=title_sz,
                    color=INK,
                    bold=True,
                    anchor=MSO_ANCHOR.MIDDLE,
                    rich=False,
                )
                if sub:
                    textbox(
                        s,
                        tx + 5.45,
                        ry + 0.06,
                        WIDTH - 6.17,
                        step - 0.12,
                        sub,
                        size=13,
                        color=MUTED,
                        anchor=MSO_ANCHOR.MIDDLE,
                    )
            else:
                ty = ry + (0.16 if sub else (step - 0.40) / 2)
                textbox(
                    s,
                    tx,
                    ty,
                    WIDTH - 0.72,
                    0.40,
                    title,
                    size=title_sz,
                    color=INK,
                    bold=True,
                    rich=False,
                )
                if sub:
                    textbox(s, tx, ty + 0.42, WIDTH - 0.72, 0.34, sub, size=13.5, color=MUTED)
            if i < n - 1:
                hairline(s, LEFT, ry + step, WIDTH, 0.012, BORDER)
    chrome(
        s,
        slide_num,
        kicker=d.get("kicker", "OVERVIEW"),
        source=d.get("source", ""),
        deck_title=deck_title,
    )
    return s


def _add_content_slide(prs, d, base, slide_num, kicker, deck_title):
    s = new_slide(prs, d.get("title", TITLES.get(d.get("type", ""), "")))
    evidence(s, d, base)
    chrome(s, slide_num, kicker=kicker, source=d.get("source", ""), deck_title=deck_title)
    return s


def _add_thanks_slide(prs, d, spec, dark=False):
    pal = FRAME_PALETTE[dark]

    s = new_slide(
        prs,
        d.get("title", TITLES["thanks"]),
        x=0.85,
        y=2.30,
        w=7.90,
        h=1.10,
        size=48,
        color=pal["title"],
        anchor=MSO_ANCHOR.TOP,
        bg=pal["bg"],
        tracking=-0.5,
        line_spacing=1.08,
    )
    rounded_box(s, 0.85, 2.05, 0.55, 0.045, pal["accent"], radius=0.022)
    if sub := d.get("subtitle"):
        textbox(
            s,
            0.85,
            3.50,
            7.80,
            1.00,
            sub,
            size=20,
            color=pal["sub"],
            line_spacing=1.32,
            bold_color=pal["title"],
            code_color=pal["code"],
        )

    hairline(s, 0.85, 5.62, 7.40, 0.015, pal["line"])
    if meta := d.get("contact") or _format_meta(spec):
        textbox(
            s,
            0.85,
            5.86,
            7.40,
            0.45,
            meta,
            size=13,
            color=pal["meta"],
            bold_color=pal["meta_bold"],
            code_color=pal["code"],
        )
    _add_swiss_panel(s, pal)
    return s


def _resolve_kicker(d, kind, section_count, current_section):
    if "kicker" in d:
        return d["kicker"]
    if kind == "tldr":
        return "EXECUTIVE SUMMARY"
    if kind == "conclusion":
        return "CONCLUSION"
    if current_section:
        return f"{section_count:02d} · {current_section}"
    return ""


def build(spec, base):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(W), Inches(H)
    dark_frame = spec.get("theme") == "framed"
    deck_title = spec.get("title", "")
    _add_title_slide(prs, spec, dark=dark_frame)

    sections = [
        (d.get("title", ""), d.get("subtitle", ""))
        for d in spec.get("slides", [])
        if d.get("type") == "section"
    ]
    total_sections = len(sections)
    section_count = 0
    current_section = ""

    for slide_num, d in enumerate(spec.get("slides", []), 2):
        kind = d.get("type", "content")
        if kind == "section":
            section_count += 1
            current_section = d.get("title", "")
            s = _add_section_slide(
                prs, d, section_count, total_sections, slide_num, dark=dark_frame
            )
        elif kind == "agenda":
            s = _add_agenda_slide(prs, d, sections, slide_num, deck_title)
        elif kind == "thanks":
            s = _add_thanks_slide(prs, d, spec, dark=dark_frame)
        else:
            kicker = _resolve_kicker(d, kind, section_count, current_section)
            s = _add_content_slide(prs, d, base, slide_num, kicker, deck_title)
        if d.get("notes"):
            s.notes_slide.notes_text_frame.text = d["notes"]
    return prs


def default_output_path(spec_path: Path) -> Path:
    if spec_path.parent.name == "json":
        return spec_path.parent.parent / f"{spec_path.stem}.pptx"
    return spec_path.with_suffix(".pptx")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    spec_path = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else default_output_path(spec_path)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    check(spec, spec_path.parent)
    out.parent.mkdir(parents=True, exist_ok=True)
    build(spec, spec_path.parent).save(out)
    print(f"Saved {out}")
