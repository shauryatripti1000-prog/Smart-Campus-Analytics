#!/usr/bin/env python3
"""
Generate the USTU S.Y. B.Tech (AIML) Mini Project — Topic Selection PDF.

Reproduces the official sample layout (960 x 540 pt, 16:9). With 3 topics the
deck assembles as:
  1  Meet the Team
  2  Topic 1 cover        3  Topic 1 Problem       4  Topic 1 Scope
  5  Topic 1 References
  6  Topic 2 cover        7  Topic 2 Problem       8  Topic 2 Scope
  9  Topic 2 References
 10  Topic 3 cover       11  Topic 3 Problem      12  Topic 3 Scope
 13  Topic 3 References
 14  Q & A               15  Thank you

Fonts, in priority order (first complete pair found in assets/ wins):
  1. Century Gothic      *gothic*.ttf / *century*.ttf (bold = name contains
                         'bold'), e.g. CenturyGothic-Regular.ttf / -Bold.ttf
  2. Jost                Jost-400.ttf / Jost-700.ttf (free Century Gothic /
                         Futura look-alike, SIL OFL)
  3. Montserrat          Montserrat-400.ttf / Montserrat-700.ttf (free
                         geometric-sans look-alike, SIL OFL)
  4. Poppins             Poppins-400.ttf / Poppins-700.ttf (bundled fallback)
Set MINI_FONT=jost|montserrat|poppins to force a family for testing.

Edit the DATA block below with the real team / topic information, then run:
  python3 generate_pdf.py [output.pdf]
"""

import glob
import os
import sys

from reportlab.lib.colors import Color
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

# --------------------------------------------------------------------------
# DATA — replace placeholders with the real information
# --------------------------------------------------------------------------
DATA = {
    "group_no": "Not Assigned Yet",          # <-- fill in once assigned (e.g. "A-07")
    "title_video_url": "https://raw.githubusercontent.com/shauryatripti1000-prog/Smart-Campus-Analytics/arena/3c702bcc-smart-campus-analytics/mini-project-pdf/videos/title-film.mp4",
    "team": [
        {"name": "Swastik Dharmendra Patil", "roll": "Roll No. : UST25R0101028"},
        {"name": "Meet Premnath Patil",      "roll": "Roll No. : Ust25R0101008"},
        {"name": "Shaurya Dinesh Dubey",     "roll": "Roll No. : UST25R0101024"},
    ],
    "topics": [
        {
            "name": "Low-Bandwidth, Privacy-Respecting Exam Proctoring",
            "short_name": "Low-Bandwidth Exam Proctoring",
            "chip": "1 · Proctoring",
            "flow": ["Camera input", "On-device AI checks", "Flag unusual events",
                     "Send short clips only", "Examiner dashboard"],
            "tagline": "Privacy first. Bandwidth smart.",
            "video_url": "https://raw.githubusercontent.com/shauryatripti1000-prog/Smart-Campus-Analytics/arena/3c702bcc-smart-campus-analytics/mini-project-pdf/videos/topic1-problem.mp4",
            "pitch": "On-device AI flags unusual exam events and shares only "
                     "short clips - no continuous streaming.",
            "highlights": ["No continuous video streaming",
                           "On-device AI monitoring", "Only short clips shared"],
            "problem_heading": "Your problem statement",
            "problem": [
                "Online exam proctoring often depends on continuous video "
                "streaming, which requires stable internet and raises privacy concerns.",
                "Students with low-bandwidth internet connections face "
                "difficulties during online exams. Continuous recording and "
                "transmission of video can also affect student privacy.",
                "Existing solutions often rely on continuous video streaming "
                "instead of processing events locally and sharing only selected "
                "evidence for review.",
            ],
            "modules_heading": "What are you going to implement?",
            "modules": [
                "Use on-device computer vision to monitor exam-related events.",
                "Flag events such as the candidate leaving the camera frame, "
                "another person appearing, a mobile phone being visible, or "
                "prolonged looking away.",
                "Send only short clips of selected events for human review.",
                "Provide an examiner dashboard to review flagged events.",
                "Expected outcome: A privacy-respecting, low-bandwidth exam "
                "proctoring prototype that identifies potentially unusual events "
                "for human review. Flags will be treated as indicators, not proof of cheating.",
            ],
            "tech": [
                ("Frontend", "React.js / Next.js, Tailwind CSS"),
                ("Backend", "Python, FastAPI"),
                ("Database", "PostgreSQL / SQLite"),
                ("AI / ML libraries", "OpenCV, MediaPipe, PyTorch, YOLO (optional)"),
                ("Tools / IDE", "VS Code, Python, GitHub"),
            ],
            "references": [
                "NIST Privacy Framework — https://www.nist.gov/privacy-framework",
                "NIST Privacy Framework 1.1 — https://csrc.nist.gov/pubs/cswp/40/nist-privacy-framework-11/final",
            ],
        },
        {
            "name": "Missing Child Alert & Search System",
            "short_name": "Missing Child Alert & Search",
            "chip": "2 · Missing Child",
            "flow": ["Verified case intake", "Risk checklist", "Tiered alerts",
                     "Sighting + GPS", "AI shortlist + review"],
            "tagline": "Every second counts.",
            "video_url": "https://raw.githubusercontent.com/shauryatripti1000-prog/Smart-Campus-Analytics/arena/3c702bcc-smart-campus-analytics/mini-project-pdf/videos/topic2-problem.mp4",
            "pitch": "Verified intake, risk-based tiered alerts, GPS sightings "
                     "and AI photo shortlisting in one place.",
            "highlights": ["Verified case intake", "Risk-based tiered alerts",
                           "AI photo shortlisting"],
            "problem_heading": "Your problem statement",
            "problem": [
                "The project aims to improve coordination and information "
                "sharing during missing-child cases through a centralized alert "
                "and search system.",
                "Missing children, their families, and the authorities involved "
                "in search operations face difficulties when information is "
                "fragmented across different departments and locations.",
                "The proposed system addresses gaps such as fragmented "
                "coordination, manual inter-state updates, slow sighting checks, "
                "and limited AI-assisted photo shortlisting.",
            ],
            "modules_heading": "What are you going to implement?",
            "modules": [
                "Provide verified missing-child case intake through authorized station officers.",
                "Include a five-question risk checklist to support risk assessment and human review.",
                "Support tiered alerts for runaway/domestic issues, accidental/lost "
                "cases, and suspected trafficking or abduction.",
                "Allow authorized users to upload sightings with GPS information "
                "and use AI-assisted photo shortlisting for human verification.",
                "Expected outcome: A centralized prototype for case reporting, "
                "risk-based alert support, sighting updates, and coordination. "
                "Departmental integrations will be simulated unless authorized APIs are available.",
            ],
            "tech": [
                ("Frontend", "React.js / Next.js, Tailwind CSS"),
                ("Backend", "Python, FastAPI"),
                ("Database", "PostgreSQL, PostGIS"),
                ("AI / ML libraries", "Scikit-learn, GeoPandas, image-processing libraries"),
                ("Tools / IDE", "VS Code, Python, GitHub, Leaflet / OpenStreetMap"),
            ],
            "references": [
                "Ministry of Women and Child Development — Mission Vatsalya: https://wcd.gov.in/",
                "AMBER Alert — https://amberalert.ojp.gov/",
            ],
        },
        {
            "name": "Lost and Found with Image Matching",
            "short_name": "Lost and Found with Image Matching",
            "chip": "3 · Lost & Found",
            "flow": ["Report lost item", "Upload found photo", "CLIP image matching",
                     "Top 3 matches", "Verify & return item"],
            "tagline": "Snap it. Match it. Return it.",
            "video_url": "https://raw.githubusercontent.com/shauryatripti1000-prog/Smart-Campus-Analytics/arena/3c702bcc-smart-campus-analytics/mini-project-pdf/videos/topic3-problem.mp4",
            "pitch": "Lost-item reports matched against found-item photos "
                     "with CLIP - top 3 matches, verified return.",
            "highlights": ["Image + text matching", "Top 3 candidate matches",
                           "Verified ownership return"],
            "problem_heading": "Your problem statement",
            "problem": [
                "Finding lost items on campus is difficult when lost and found "
                "reports are shared informally and manually.",
                "Students, faculty, staff, and security desk personnel face "
                "difficulties reporting, identifying, and returning lost belongings.",
                "Informal reporting systems lack centralized records and efficient "
                "image-based matching between lost-item descriptions and found-item photographs.",
            ],
            "modules_heading": "What are you going to implement?",
            "modules": [
                "Allow users to report lost items with descriptions, locations, and dates.",
                "Allow finders or security desk staff to upload photographs of found items.",
                "Use pretrained CLIP to compare item images with text descriptions "
                "and return the top three candidate matches.",
                "Keep found-item photographs hidden from claimants and verify "
                "ownership using private identifying details before returning an item.",
                "Expected outcome: A campus Lost and Found web application that "
                "supports image-text matching and a human-verified item-return process.",
            ],
            "tech": [
                ("Frontend", "HTML, CSS, JavaScript, Bootstrap"),
                ("Backend", "Python, Django"),
                ("Database", "SQLite"),
                ("AI / ML libraries", "OpenAI CLIP, PyTorch, Transformers"),
                ("Tools / IDE", "VS Code, Python, GitHub"),
            ],
            "references": [
                "CLIP Research Paper — https://arxiv.org/abs/2103.00020",
                "OpenAI CLIP GitHub Repository — https://github.com/openai/CLIP",
                "Django Documentation — https://docs.djangoproject.com/en/5.2/",
                "Bootstrap Documentation — https://getbootstrap.com/docs/",
            ],
        },
    ],
}

# --------------------------------------------------------------------------
# Design tokens (sampled from the official PDF)
# --------------------------------------------------------------------------
W, H = 960, 540
ACCENT = Color(0.161, 0.22, 0.592)      # #293897 brand blue
NAVY = Color(0.11, 0.153, 0.439)        # #1C2770 headings
INK = Color(0.122, 0.141, 0.2)          # #1F2433 body text
CARD = Color(0.933, 0.941, 0.98)        # #EEF0FA light card
BORDER = Color(0.835, 0.851, 0.933)     # #D5D9EE borders
MUTED = Color(0.42, 0.439, 0.502)       # #6B7080 muted text
WHITE = Color(1, 1, 1)
GOLD = Color(0.949, 0.718, 0.251)       # #F2B740 warm accent for highlights

# "Judge-wow" enhancements (glowing covers, flow strips, links, bookmarks).
# Set MINI_ENHANCED=0 to regenerate the plain sample-matching deck.
ENHANCED = os.environ.get("MINI_ENHANCED", "1") not in ("0", "false", "no")
TRANSITIONS = ENHANCED and \
    os.environ.get("MINI_TRANSITIONS", "1") not in ("0", "false", "no")

EYEBROW = "S.Y. B.TECH ·  MINI PROJECT"
FOOTER_TMPL = "Universal SkillTech University  |  Dept. of AIML      {:02d}"


# --------------------------------------------------------------------------
# Fonts: Century Gothic if present, else the closest free look-alike in
# assets/ (Jost, then Montserrat), else the bundled Poppins fallback.
# MINI_FONT=jost|montserrat|poppins overrides the choice (used for testing).
# --------------------------------------------------------------------------
def _find_named(words, want_bold):
    for f in sorted(glob.glob(os.path.join(ASSETS, "*.ttf"))):
        base = os.path.basename(f).lower()
        if not any(w in base for w in words):
            continue
        is_bold = ("bold" in base) or ("700" in base) or ("600" in base)
        if is_bold == want_bold:
            return f
    return None


_FONT_FAMILIES = [
    ("CenturyGothic", ("gothic", "century")),
    ("Jost", ("jost",)),
    ("Montserrat", ("montserrat",)),
]
_override = os.environ.get("MINI_FONT", "").lower()
REG = BOLD = None
if _override != "poppins":
    _order = list(_FONT_FAMILIES)
    if _override:
        _order.sort(key=lambda t: 0 if _override in t[0].lower() else 1)
    for _label, _words in _order:
        _reg = _find_named(_words, False)
        _bold = _find_named(_words, True)
        if not (_reg and _bold):
            continue
        try:
            pdfmetrics.registerFont(TTFont(_label, _reg))
            pdfmetrics.registerFont(TTFont(_label + "-Bold", _bold))
            REG, BOLD = _label, _label + "-Bold"
            print(f"fonts: using {_reg!r} / {_bold!r}")
            break
        except Exception as exc:                  # e.g. CFF/OTF — try next
            print(f"warning: cannot use {_label} ({exc}); trying next family")
if REG is None:
    REG, BOLD = "Poppins", "Poppins-Bold"
    pdfmetrics.registerFont(TTFont(REG, os.path.join(ASSETS, "Poppins-400.ttf")))
    pdfmetrics.registerFont(TTFont(BOLD, os.path.join(ASSETS, "Poppins-700.ttf")))
    print("fonts: using Poppins (bundled fallback)")

IMG_LOGO_BLUE = ImageReader(os.path.join(ASSETS, "logo_blue_rgb.png"))
IMG_LOGO_WHITE = ImageReader(os.path.join(ASSETS, "logo_white_rgb.png"))
IMG_WATERMARK = ImageReader(os.path.join(ASSETS, "watermark_rgb.png"))
IMG_LOGO_BIG = ImageReader(os.path.join(ASSETS, "logo_big_rgb.png"))


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------
def fit_size(c, text, font, size, max_w, floor=8.0):
    """Shrink font size until the text fits max_w."""
    while size > floor and c.stringWidth(text, font, size) > max_w:
        size -= 0.5
    return size


def wrap(c, text, font, size, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if c.stringWidth(trial, font, size) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def top_rounded_rect(c, x, y, w, h, r):
    """Rectangle with only the top two corners rounded (person icon body)."""
    k = 0.5523 * r
    p = c.beginPath()
    p.moveTo(x, y)
    p.lineTo(x, y + h - r)
    p.curveTo(x, y + h - r + k, x + r - k, y + h, x + r, y + h)
    p.lineTo(x + w - r, y + h)
    p.curveTo(x + w - r + k, y + h, x + w, y + h - r + k, x + w, y + h - r)
    p.lineTo(x + w, y)
    p.close()
    c.drawPath(p, stroke=0, fill=1)


def footer_line(c):
    c.setStrokeColor(BORDER)
    c.setLineWidth(0.75)
    c.line(54, 53.28, 905.98, 53.28)


def footer_logo(c, white=False):
    img = IMG_LOGO_WHITE if white else IMG_LOGO_BLUE
    c.drawImage(img, 54, 15.84, 96.72, 30.24)


def footer_text(c, page_no, white=False):
    c.setFont(REG, 11.04)
    c.setFillColor(WHITE if white else MUTED)
    c.drawRightString(906, 29.544, FOOTER_TMPL.format(page_no))


def header(c, title):
    """White content page header: accent tick + eyebrow + big title."""
    c.setFillColor(ACCENT)
    c.rect(54, 480.24, 25.2, 4.32, stroke=0, fill=1)
    c.setFillColor(ACCENT)
    c.setFont(BOLD, 12)
    c.drawString(90.024, 477.9, EYEBROW)
    c.setFillColor(NAVY)
    size = fit_size(c, title, BOLD, 36, 852)
    c.setFont(BOLD, size)
    c.drawString(54, 422.14, title)


def subtitle(c, text):
    c.setFillColor(ACCENT)
    size = fit_size(c, text, BOLD, 14.04, 852)
    c.setFont(BOLD, size)
    c.drawString(54, 385.9, text)


def footer(c, page_no, kind="white"):
    """kind: 'white' (content pages), 'blue' (cover/Q&A), 'plain' (thank you)."""
    if kind == "white":
        footer_line(c)
        footer_logo(c, white=False)
        footer_text(c, page_no, white=False)
    elif kind == "blue":
        footer_logo(c, white=True)
        footer_text(c, page_no, white=True)
    else:  # plain
        footer_line(c)
        footer_text(c, page_no, white=False)


def glow_circles(c, color=WHITE, alpha=0.07):
    """Soft translucent circles behind cover/Q&A content."""
    c.saveState()
    c.setFillColor(color)
    c.setFillAlpha(alpha)
    c.circle(880, 475, 190, stroke=0, fill=1)
    c.circle(55, 35, 150, stroke=0, fill=1)
    c.circle(690, 55, 110, stroke=0, fill=1)
    c.restoreState()


def topic_badge(c, idx):
    """Small 'TOPIC n' pill in the top-right of content pages."""
    if not ENHANCED:
        return
    label = f"TOPIC {idx}"
    c.setFont(BOLD, 11)
    w = c.stringWidth(label, BOLD, 11) + 30
    x, y, h = 906 - w, 468, 24
    c.setFillColor(NAVY)
    c.roundRect(x, y, w, h, 12, stroke=0, fill=1)
    c.setFillColor(GOLD)
    c.circle(x + 12, y + h / 2, 3.2, stroke=0, fill=1)
    c.setFillColor(WHITE)
    c.drawCentredString(x + w / 2 + 5, y + 8.2, label)


def flow_strip(c, topic):
    """'HOW IT WORKS' step strip in the gap below the Scope cards."""
    if not ENHANCED:
        return
    steps = topic.get("flow", [])
    if not steps:
        return
    c.setFont(BOLD, 9)
    c.setFillColor(MUTED)
    c.drawString(54, 106.3, "HOW IT WORKS")
    c.setFillColor(NAVY)
    c.roundRect(54, 60, 852, 42, 10, stroke=0, fill=1)
    n = len(steps)
    left, right = 124, 832
    centers = [left + (right - left) * (i / (n - 1)) if n > 1
               else (left + right) / 2 for i in range(n)]
    if n > 1:                                   # connector + arrowheads
        c.saveState()
        c.setStrokeColor(WHITE)
        c.setStrokeAlpha(0.45)
        c.setLineWidth(1.2)
        c.line(centers[0], 90, centers[-1], 90)
        c.restoreState()
        c.setFillColor(GOLD)
        for a, b in zip(centers, centers[1:]):
            mx = (a + b) / 2
            p = c.beginPath()
            p.moveTo(mx - 4, 85.5)
            p.lineTo(mx + 5, 90)
            p.lineTo(mx - 4, 94.5)
            p.close()
            c.drawPath(p, stroke=0, fill=1)
    for i, (cx, label) in enumerate(zip(centers, steps), 1):
        c.setFillColor(GOLD)
        c.circle(cx, 90, 10, stroke=0, fill=1)
        c.setFillColor(NAVY)
        c.setFont(BOLD, 11)
        c.drawCentredString(cx, 86.4, str(i))
        avail = 2 * min(cx - 62, 898 - cx)
        size = fit_size(c, label, REG, 10.5, min(152, avail), floor=8.5)
        c.setFont(REG, size)
        c.setFillColor(WHITE)
        c.drawCentredString(cx, 68.3, label)


def problem_panels(c, topic, idx):
    """Below-card panels on Problem pages: video poster + key-idea pills.

    Left: navy 'Watch the Explainer' poster with a gold play button. If the
    topic has a "video_url" in DATA the whole panel is clickable; otherwise
    it shows a VIDEO COMING SOON pill (placeholder until links are supplied).
    Right: the topic's three highlight pills, stacked.
    """
    if not ENHANCED:
        return
    # --- video poster (left) ---
    x, y, w, h = 54, 64, 500, 76
    c.setFillColor(NAVY)
    c.roundRect(x, y, w, h, 12, stroke=0, fill=1)
    cx, cy = 112, y + h / 2
    c.setFillColor(GOLD)
    c.circle(cx, cy, 24, stroke=0, fill=1)
    p = c.beginPath()
    p.moveTo(cx - 8, cy - 12)
    p.lineTo(cx - 8, cy + 12)
    p.lineTo(cx + 13, cy)
    p.close()
    c.setFillColor(NAVY)
    c.drawPath(p, stroke=0, fill=1)
    url = topic.get("video_url")
    c.setFillColor(WHITE)
    c.setFont(BOLD, 15)
    c.drawString(152, y + 52, "Watch the Explainer")
    c.setFillColor(CARD)
    c.setFont(REG, 11.5)
    c.drawString(152, y + 31, f"Problem statement video · Topic {idx}")
    if url:
        c.setFillColor(GOLD)
        c.roundRect(152, y + 6, 104, 18, 9, stroke=0, fill=1)
        c.setFillColor(NAVY)
        c.setFont(BOLD, 9)
        c.drawCentredString(152 + 52, y + 12.2, "PLAY VIDEO")
        c.linkURL(url, (x, y, x + w, y + h), relative=0)
    else:
        c.setStrokeColor(GOLD)
        c.setLineWidth(1)
        c.roundRect(152, y + 6, 132, 18, 9, stroke=1, fill=0)
        c.setFillColor(GOLD)
        c.setFont(BOLD, 8.5)
        c.drawCentredString(152 + 66, y + 12.4, "VIDEO COMING SOON")
    # --- key-idea pills (right, stacked) ---
    hx, hw, row_h, gap, top = 570, 336, 22, 5, y + h
    for i, label in enumerate(topic.get("highlights", [])[:3]):
        ry = top - (i + 1) * row_h - i * gap
        c.setFillColor(CARD)
        c.setStrokeColor(BORDER)
        c.setLineWidth(1)
        c.roundRect(hx, ry, hw, row_h, 8, stroke=1, fill=1)
        c.setFillColor(GOLD)
        c.circle(hx + 16, ry + row_h / 2, 3.5, stroke=0, fill=1)
        size = fit_size(c, label, BOLD, 11.5, hw - 44, floor=9.5)
        c.setFont(BOLD, size)
        c.setFillColor(NAVY)
        c.drawString(hx + 28, ry + row_h / 2 - size * 0.36, label)


def cover_chips(c, idx, total):
    """Clickable topic-navigation pills along the bottom of a cover page."""
    if not ENHANCED or total < 1:
        return
    topics = DATA.get("topics", [])
    chip_w, chip_h, gap, y, x = 176, 28, 14, 72, 54
    for i in range(1, total + 1):
        label = topics[i - 1].get("chip", f"{i} Topic {i}") \
            if i - 1 < len(topics) else f"{i} Topic {i}"
        current = (i == idx)
        if current:
            c.setFillColor(GOLD)
            c.roundRect(x, y, chip_w, chip_h, 14, stroke=0, fill=1)
        else:
            c.saveState()
            c.setFillColor(WHITE)
            c.setFillAlpha(0.16)
            c.roundRect(x, y, chip_w, chip_h, 14, stroke=0, fill=1)
            c.setFillAlpha(0.55)
            c.setStrokeColor(WHITE)
            c.roundRect(x, y, chip_w, chip_h, 14, stroke=1, fill=0)
            c.restoreState()
        c.setFillColor(NAVY if current else WHITE)
        size = fit_size(c, label, BOLD, 11, chip_w - 20, floor=9)
        c.setFont(BOLD, size)
        c.drawCentredString(x + chip_w / 2, y + 9.8, label)
        c.linkRect("", f"topic{i}_cover", (x, y, x + chip_w, y + chip_h),
                   relative=0)
        x += chip_w + gap


def draw_bullets(c, items, x, y0, size, max_w, leading, font=None, color=None,
                 floor=11.0, y_min=120.0):
    """Bulleted list with wrapping + auto fit inside the card.

    Both the font size AND the leading shrink together (leading is capped
    so the last baseline stays at or above y_min) until the whole list fits
    above y_min. Lists that already fit keep the original size/leading.
    """
    font = font or REG
    color = color or INK
    start_size = size
    while True:
        laid = []
        for it in items:
            laid.extend(wrap(c, "• " + it, font, size, max_w))
        if len(laid) <= 1:
            break
        max_leading = (y0 - y_min) / (len(laid) - 1)
        if max_leading >= 1.3 * size or size <= floor:
            leading = min(leading * size / start_size, max_leading)
            break
        size -= 0.5
    c.setFont(font, size)
    c.setFillColor(color)
    y = y0
    for line in laid:
        c.drawString(x, y, line)
        y -= leading


def draw_numbered(c, items, x, y0, size, max_w, leading, y_min=131.0,
                  floor=10.0):
    """Numbered list [1.] with hanging indent + auto shrink."""
    while True:
        laid = []          # (line, indent)
        for i, it in enumerate(items, 1):
            prefix = f"{i}. "
            lines = wrap(c, prefix + it, REG, size, max_w)
            hang = c.stringWidth(prefix, REG, size)
            for j, ln in enumerate(lines):
                laid.append((ln, 0 if j == 0 else hang))
        if y0 - (len(laid) - 1) * leading >= y_min or size <= floor:
            break
        size -= 0.5
    c.setFont(REG, size)
    c.setFillColor(INK)
    y = y0
    for ln, hang in laid:
        x_line = x + hang
        c.drawString(x_line, y, ln)
        if ENHANCED and "http" in ln:
            j = ln.index("http")
            url = ln[j:].strip()
            xu = x_line + c.stringWidth(ln[:j], REG, size)
            wu = c.stringWidth(url, REG, size)
            c.setStrokeColor(ACCENT)
            c.setLineWidth(0.9)
            c.line(xu, y - 3.2, xu + wu, y - 3.2)
            c.linkURL(url, (xu, y - 3.2, xu + wu, y + size * 0.85),
                      relative=0)
        y -= leading


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------
def page_title_launch(c, page_no):
    """Dramatic opening title page (enhanced only): particles + glowing type
    + PLAY TITLE FILM button linking to the title-reveal video."""
    c.setFillColor(NAVY)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.saveState()                               # soft accent glows
    c.setFillColor(ACCENT)
    c.setFillAlpha(0.55)
    c.circle(720, 430, 260, stroke=0, fill=1)
    c.circle(170, 70, 180, stroke=0, fill=1)
    c.restoreState()
    for i in range(110):                        # deterministic particles
        x = (i * 167.3 + 40) % W
        y = (i * 97.7 + 30) % H
        c.setFillColor(GOLD if i % 4 == 0 else WHITE)
        c.setFillAlpha(0.16 + 0.04 * (i % 7))
        c.circle(x, y, 0.9 + (i % 5) * 0.35, stroke=0, fill=1)
    c.setFillAlpha(1)
    c.setFillColor(GOLD)
    c.setFont(BOLD, 13)
    c.drawCentredString(480, 432, "S.Y. B.TECH ·  AIML MINI PROJECT")
    for text, ty, core in [("THREE IDEAS.", 338, WHITE),
                           ("ONE TEAM.", 256, GOLD)]:
        c.saveState()                           # glow halo (offset copies)
        c.setFillColor(core)
        c.setFillAlpha(0.20)
        c.setFont(BOLD, 68)
        for dx, dy in ((3, 3), (-3, 3), (3, -3), (-3, -3), (0, 4), (0, -4)):
            c.drawCentredString(480 + dx, ty + dy, text)
        c.restoreState()
        c.setFillColor(core)
        c.setFont(BOLD, 68)
        c.drawCentredString(480, ty, text)
    c.setFillColor(GOLD)
    c.rect(390, 222, 180, 4, stroke=0, fill=1)
    c.setFont(BOLD, 16)
    c.drawCentredString(480, 194, "PROTECT  ·  LOCATE  ·  RETURN")
    c.setFillColor(CARD)
    c.setFont(REG, 13.5)
    c.drawCentredString(480, 166,
                        "Three student-built systems for a safer, smarter campus.")
    x, y, w, h = 365, 92, 230, 36               # PLAY TITLE FILM pill
    c.setFillColor(GOLD)
    c.roundRect(x, y, w, h, 18, stroke=0, fill=1)
    p = c.beginPath()
    p.moveTo(x + 24, y + 9)
    p.lineTo(x + 24, y + 27)
    p.lineTo(x + 38, y + 18)
    p.close()
    c.setFillColor(NAVY)
    c.drawPath(p, stroke=0, fill=1)
    c.setFont(BOLD, 12.5)
    c.drawCentredString(x + w / 2 + 18, y + 11.5, "PLAY TITLE FILM")
    if DATA.get("title_video_url"):
        c.linkURL(DATA["title_video_url"], (x, y, x + w, y + h), relative=0)
    footer(c, page_no, "blue")


def page_team(c, data, page_no):
    c.setFillColor(WHITE)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    header(c, "Meet the Team")

    team = data["team"][:4]
    n = len(team)
    card_w = 183.6
    x_start, x_end = 67.44, 892.56            # sample's symmetric margins
    gap = (x_end - x_start - n * card_w) / (n - 1) if n > 1 else 0.0
    xs = [x_start + i * (card_w + gap) for i in range(n)]

    for x0, member in zip(xs, team):
        c.setFillColor(CARD)
        c.roundRect(x0, 129.6, card_w, 241.2, 11.016, stroke=0, fill=1)
        if ENHANCED:                            # accent bar inside card top
            c.setFillColor(ACCENT)
            c.roundRect(x0 + 10, 354.8, card_w - 20, 10, 5, stroke=0, fill=1)
        cx = x0 + card_w / 2
        # avatar
        c.setFillColor(WHITE)
        c.setStrokeColor(BORDER)
        c.setLineWidth(1)
        c.circle(cx, 293.4, 55.8, stroke=1, fill=1)
        if ENHANCED:                            # initials instead of icon
            parts = member["name"].split()
            initials = (parts[0][0] + parts[-1][0]).upper()
            c.setFillColor(NAVY)
            c.setFont(BOLD, 26)
            c.drawCentredString(cx, 293.4 - 9.5, initials)
        else:
            c.setFillColor(BORDER)
            c.circle(cx, 316.08, 15.12, stroke=0, fill=1)
            top_rounded_rect(c, cx - 28.8, 259.2, 57.6, 36, 6)
        # name + roll
        name = member["name"]
        size = fit_size(c, name, BOLD, 17.04, card_w - 16, floor=11)
        c.setFont(BOLD, size)
        c.setFillColor(INK)
        c.drawCentredString(cx, 206.57, name)
        roll = member["roll"]
        size = fit_size(c, roll, REG, 12.96, card_w - 16, floor=9)
        c.setFont(REG, size)
        c.setFillColor(MUTED)
        c.drawCentredString(cx, 178.13, roll)

    # GROUP NO. pill (grows to fit the label, left edge fixed at x=54)
    label = "GROUP NO. :  " + data["group_no"]
    c.setFont(BOLD, 15)
    pill_w = max(187.2, pdfmetrics.stringWidth(label, BOLD, 15) + 36)
    c.setFillColor(ACCENT)
    c.roundRect(54, 72, pill_w, 36, 18, stroke=0, fill=1)
    c.setFillColor(WHITE)
    c.drawCentredString(54 + pill_w / 2, 84.264, label)

    footer(c, page_no, "white")


def page_cover(c, topic, idx, total, page_no):
    # Solid brand blue (not a gradient) so the pre-composited watermark
    # blends seamlessly, exactly as in the sample.
    c.setFillColor(ACCENT)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    # watermark globe (drawn 395.64 wide, clipped by page edge — as in sample)
    c.drawImage(IMG_WATERMARK, 585.6, 122.4, 395.64, 331.2)
    if ENHANCED:
        glow_circles(c, WHITE, 0.06)
        # giant ghost topic number behind the title area's right side
        c.saveState()
        c.setFillColor(WHITE)
        c.setFillAlpha(0.10)
        c.setFont(BOLD, 170)
        c.drawString(598, 148, f"{idx:02d}")
        c.restoreState()

    c.setFillColor(WHITE)
    c.rect(54, 352.08, 25.2, 4.32, stroke=0, fill=1)
    c.setFont(BOLD, 12.96)
    c.drawString(90.024, 349.39, EYEBROW)

    # Topic title — auto-size + wrap to up to 3 lines, centred as a block
    text = topic["name"]
    max_w = 515.6
    size = 54.024
    while size > 22:
        lines = wrap(c, text, BOLD, size, max_w)
        if len(lines) <= 3 and (len(lines) - 1) * size * 1.18 <= 100:
            break
        size -= 0.5
    line_h = size * 1.18
    n = len(lines)
    first_baseline = 270 + (n - 1) * line_h / 2      # block centred at y=270
    # ...but never let a tall (2-3 line) title crowd the eyebrow above it
    # (eyebrow baseline 349.39, tick bottom 352.08): keep the first line's
    # cap-top (baseline + ~0.72*size) at or below y=320, leaving a clear
    # ~29pt gap below the eyebrow baseline.
    first_baseline = min(first_baseline, 320 - 0.72 * size)
    c.setFont(BOLD, size)
    c.setFillColor(WHITE)
    y = first_baseline
    for ln in lines:
        c.drawString(54, y, ln)
        y -= line_h
    last_baseline = first_baseline - (n - 1) * line_h
    topic_y = max(150.0, last_baseline - 30)
    c.setFillColor(CARD)
    c.setFont(REG, 15.96)
    c.drawString(54, topic_y, f"Topic {idx} of {total}")
    if ENHANCED and topic.get("tagline"):
        c.setFillColor(GOLD)
        c.setFont(BOLD, 15.96)
        c.drawString(54, max(128.0, topic_y - 28), topic["tagline"])

    cover_chips(c, idx, total)
    footer(c, page_no, "blue")


def page_problem(c, topic, idx, page_no):
    c.setFillColor(WHITE)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    header(c, "Problem Statement")
    subtitle(c, f"Topic {idx}  ·  {topic['name']}")
    topic_badge(c, idx)

    # light card + left accent bar (exact sample geometry; in the enhanced
    # edition the card ends higher to leave room for the video poster panel)
    card_bottom = 148 if ENHANCED else 115.2
    card_h = 360 - card_bottom
    c.setFillColor(CARD)
    c.roundRect(54, card_bottom, 852, card_h, 9.792, stroke=0, fill=1)
    c.setFillColor(ACCENT)
    c.rect(54, card_bottom, 6.48, card_h, stroke=0, fill=1)

    heading = topic.get("problem_heading", "Your problem statement")
    size = fit_size(c, heading, REG, 18, 789.6)
    c.setFont(REG, size)
    c.setFillColor(INK)
    c.drawString(86.4, 320.83, heading)

    if ENHANCED:
        draw_bullets(c, topic["problem"], 86.4, 278, 18, 789.6, 25.56,
                     font=REG, color=INK, floor=12, y_min=162)
        problem_panels(c, topic, idx)
    else:
        draw_bullets(c, topic["problem"], 86.4, 269.59, 18, 789.6, 25.56,
                     font=REG, color=INK, floor=12)

    footer(c, page_no, "white")


def page_scope(c, topic, idx, page_no):
    c.setFillColor(WHITE)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    header(c, "Scope & Technologies")
    subtitle(c, f"Topic {idx}  ·  {topic['name']}")
    topic_badge(c, idx)

    # two white cards with top accent bars (exact sample geometry)
    for x0 in (54, 494.4):
        c.setFillColor(WHITE)
        c.setStrokeColor(BORDER)
        c.setLineWidth(1)
        c.roundRect(x0, 115.2, 411.6, 244.8, 9.792, stroke=1, fill=1)
        c.setFillColor(ACCENT)
        c.rect(x0, 353.52, 411.6, 6.48, stroke=0, fill=1)

    # left: modules
    heading = topic.get("modules_heading", "What are you going to implement?")
    c.setFillColor(NAVY)
    size = fit_size(c, heading, BOLD, 18, 358.8)
    c.setFont(BOLD, size)
    c.drawString(82.8, 317.23, heading)
    draw_bullets(c, topic["modules"], 82.8, 275.95, 15.96, 358.8, 25.2,
                 font=REG, color=INK, floor=10.0, y_min=130.0)

    # right: technologies ("Label : value")
    tech_bullets = [f"{label} : {value}" for label, value in topic["tech"]]
    heading = "Using which technologies?"
    c.setFillColor(NAVY)
    size = fit_size(c, heading, BOLD, 18, 358.75)
    c.setFont(BOLD, size)
    c.drawString(523.25, 317.23, heading)
    draw_bullets(c, tech_bullets, 523.25, 275.95, 15.96, 358.75, 25.2,
                 font=REG, color=INK, floor=11)

    flow_strip(c, topic)
    footer(c, page_no, "white")


def page_references(c, topic, page_no):
    c.setFillColor(WHITE)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    header(c, "References")
    subtitle(c, f"Topic {page_references_idx}  ·  {topic['name']}")
    topic_badge(c, page_references_idx)

    # light card + left accent bar (same as Problem Statement page)
    c.setFillColor(CARD)
    c.roundRect(54, 115.2, 852, 244.8, 9.792, stroke=0, fill=1)
    c.setFillColor(ACCENT)
    c.rect(54, 115.2, 6.48, 244.8, stroke=0, fill=1)

    draw_numbered(c, topic.get("references", []), 86.4, 330.0, 15.5,
                  789.6, 24.0, y_min=131.0)

    footer(c, page_no, "white")


# index tag injected per call so the references subtitle reads "Topic N"
page_references_idx = 1


def _agenda_icon(c, idx, cx, cy):
    """Simple vector icon per topic, drawn inside a white circle."""
    c.setFillColor(WHITE)
    c.setStrokeColor(BORDER)
    c.setLineWidth(1)
    c.circle(cx, cy, 27, stroke=1, fill=1)
    c.setStrokeColor(ACCENT)
    c.setFillColor(ACCENT)
    c.setLineWidth(3.2)
    if idx == 1:                                # eye (proctoring)
        c.ellipse(cx - 16, cy - 10, cx + 16, cy + 10, stroke=1, fill=0)
        c.circle(cx, cy, 5.5, stroke=0, fill=1)
    elif idx == 2:                              # map pin (missing child)
        c.circle(cx, cy + 3, 11, stroke=0, fill=1)
        p = c.beginPath()
        p.moveTo(cx - 10, cy - 1)
        p.lineTo(cx + 10, cy - 1)
        p.lineTo(cx, cy - 17)
        p.close()
        c.drawPath(p, stroke=0, fill=1)
        c.setFillColor(WHITE)
        c.circle(cx, cy + 3, 4.5, stroke=0, fill=1)
    else:                                       # magnifier (lost & found)
        c.setLineCap(1)
        c.circle(cx - 4, cy + 3, 11, stroke=1, fill=0)
        c.line(cx + 4, cy - 5, cx + 15, cy - 16)


def page_agenda(c, topics, page_no):
    """'Three Ideas. One Team.' - clickable topic cards (enhanced only)."""
    c.setFillColor(WHITE)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    header(c, "Three Ideas. One Team.")
    subtitle(c, "Select any topic card to jump straight to its presentation")

    card_w, card_h, y0 = 272, 212, 148
    for i, topic in enumerate(topics, 1):
        x = 54 + (i - 1) * (card_w + 18)
        c.setFillColor(CARD)
        c.setStrokeColor(BORDER)
        c.setLineWidth(1)
        c.roundRect(x, y0, card_w, card_h, 14, stroke=1, fill=1)
        c.setFillColor(ACCENT)                  # top accent strip
        c.roundRect(x + 12, y0 + card_h - 16, card_w - 24, 7, 3.5,
                    stroke=0, fill=1)
        # big number + icon
        c.setFillColor(NAVY)
        c.setFont(BOLD, 30)
        c.drawString(x + 20, y0 + card_h - 58, f"{i:02d}")
        _agenda_icon(c, i, x + card_w - 44, y0 + card_h - 46)
        # short title (wrapped, up to 2 lines)
        c.setFillColor(NAVY)
        ty = y0 + card_h - 92
        for ln in wrap(c, topic.get("short_name", topic["name"]), BOLD, 16.5,
                       card_w - 40)[:2]:
            c.setFont(BOLD, 16.5)
            c.drawString(x + 20, ty, ln)
            ty -= 21
        # pitch
        c.setFillColor(MUTED)
        c.setFont(REG, 12.5)
        for ln in wrap(c, topic.get("pitch", ""), REG, 12.5, card_w - 40)[:4]:
            c.drawString(x + 20, ty, ln)
            ty -= 17
        # button
        by = y0 + 10
        c.setFillColor(ACCENT)
        c.roundRect(x + 20, by, 132, 27, 13.5, stroke=0, fill=1)
        c.setFillColor(WHITE)
        c.setFont(BOLD, 10.5)
        c.drawCentredString(x + 20 + 66, by + 9.6, "OPEN TOPIC")
        c.linkRect("", f"topic{i}_cover", (x, y0, x + card_w, y0 + card_h),
                   relative=0)
    footer(c, page_no, "white")


def page_qa(c, page_no):
    c.setFillColor(ACCENT)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.drawImage(IMG_WATERMARK, 585.6, 122.4, 395.64, 331.2)
    if ENHANCED:
        glow_circles(c, WHITE, 0.06)

    c.setFillColor(WHITE)
    c.rect(54, 370.08, 25.2, 4.32, stroke=0, fill=1)
    c.setFont(BOLD, 12.984)
    c.drawString(90.024, 367.42, "Q & A")

    c.setFont(BOLD, 66.024)
    c.drawString(54, 284.83, "Questions?")

    c.setFillColor(CARD)
    c.setFont(REG, 15.96)
    c.drawString(54, 232.73,
                 "We welcome your questions, feedback and suggestions.")

    footer(c, page_no, "blue")


def page_thanks(c, data, page_no):
    c.setFillColor(WHITE)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    if ENHANCED:
        glow_circles(c, ACCENT, 0.07)
    c.drawImage(IMG_LOGO_BIG, 328.8, 380.88, 301.68, 94.32)

    c.setFillColor(NAVY)
    c.setFont(BOLD, 66.024)
    c.drawCentredString(480, 277.63, "Thank you.")

    c.setFillColor(ACCENT)
    c.setFont(BOLD, 12.96)
    c.drawCentredString(480, 228.41, "S.Y. B.TECH. AIML  ·  MINI PROJECT")

    label = "GROUP NO. :  " + data["group_no"]
    c.setFont(BOLD, 15)
    pill_w = max(201.6, pdfmetrics.stringWidth(label, BOLD, 15) + 36)
    c.setFillColor(ACCENT)
    c.roundRect(480 - pill_w / 2, 151.2, pill_w, 39.6, 19.8, stroke=0, fill=1)
    c.setFillColor(WHITE)
    c.drawCentredString(480, 165.29, label)

    footer(c, page_no, "plain")


# --------------------------------------------------------------------------
def _add_transitions(path):
    """Post-process with pypdf: fade transition on every page + viewer prefs.

    Best-effort only (Acrobat honours /Trans; other viewers ignore it).
    MINI_TRANSITIONS=0 disables. Links/outlines are preserved by pypdf's
    append and verified by the build checks.
    """
    try:
        from pypdf import PdfReader, PdfWriter
        from pypdf.generic import (BooleanObject, DictionaryObject,
                                   FloatObject, NameObject)
    except Exception as exc:
        print(f"warning: page transitions skipped ({exc})")
        return
    reader = PdfReader(path)
    writer = PdfWriter()
    writer.append(reader)
    for page in writer.pages:
        trans = DictionaryObject()
        trans[NameObject("/S")] = NameObject("/Fade")
        trans[NameObject("/D")] = FloatObject(0.8)
        page[NameObject("/Trans")] = trans
    prefs = DictionaryObject()
    prefs[NameObject("/FitWindow")] = BooleanObject(True)
    prefs[NameObject("/HideToolbar")] = BooleanObject(False)
    writer.root_object[NameObject("/ViewerPreferences")] = prefs
    writer.root_object[NameObject("/PageMode")] = NameObject("/UseOutlines")
    # Embed the topic explainer MP4s as attachments inside the PDF file
    # (openable from the viewer's Attachments panel; panels link outside).
    for i in (1, 2, 3):
        vp = os.path.join(HERE, "videos", f"topic{i}-problem.mp4")
        if os.path.exists(vp):
            with open(vp, "rb") as fh:
                writer.add_attachment(f"topic{i}-problem.mp4", fh.read())
            print(f"attachment: topic{i}-problem.mp4 embedded in PDF")
    tp = os.path.join(HERE, "videos", "title-film.mp4")
    if os.path.exists(tp):
        with open(tp, "rb") as fh:
            writer.add_attachment("title-film.mp4", fh.read())
        print("attachment: title-film.mp4 embedded in PDF")
    tmp = path + ".tmp"
    with open(tmp, "wb") as fh:
        writer.write(fh)
    os.replace(tmp, path)
    print("transitions: 0.8s fade added to all pages")


def build(data=None, out_path=None):
    global page_references_idx
    data = data or DATA
    out_path = out_path or os.path.join(
        HERE, "USTU_AIML_SY_Mini_Project_Topic_Selection.pdf")
    c = canvas.Canvas(out_path, pagesize=(W, H))
    c.setTitle("S.Y. B.Tech AIML - Mini Project Topic Selection")
    c.setAuthor("Universal SkillTech University - Dept. of AIML")
    if ENHANCED:
        c.setSubject("Interactive mini-project topic selection deck: "
                     "exam proctoring, missing-child alerts, lost & found")
        c.setKeywords("AIML,mini project,exam proctoring,missing child,"
                      "lost and found,CLIP")

    def _bm(key, title, level=0):
        if ENHANCED:
            c.bookmarkPage(key)
            c.addOutlineEntry(title, key, level=level, closed=False)

    topics = data["topics"]
    total = len(topics)
    page_no = 1

    if ENHANCED:
        _bm("title", "Title Film")
        page_title_launch(c, page_no); page_no += 1; c.showPage()
    _bm("team", "Meet the Team")
    page_team(c, data, page_no); page_no += 1; c.showPage()
    if ENHANCED:
        _bm("agenda", "Three Topics at a Glance")
        page_agenda(c, topics, page_no); page_no += 1; c.showPage()
    for i, topic in enumerate(topics, start=1):
        short = topic.get("short_name", topic["name"])
        _bm(f"topic{i}_cover", f"Topic {i} - {short}")
        page_cover(c, topic, i, total, page_no)
        page_no += 1; c.showPage()
        _bm(f"topic{i}_problem", "Problem Statement", level=1)
        page_problem(c, topic, i, page_no)
        page_no += 1; c.showPage()
        _bm(f"topic{i}_scope", "Scope & Technologies", level=1)
        page_scope(c, topic, i, page_no)
        page_no += 1; c.showPage()
        _bm(f"topic{i}_refs", "References", level=1)
        page_references_idx = i
        page_references(c, topic, page_no)
        page_no += 1; c.showPage()
    _bm("qa", "Q & A")
    page_qa(c, page_no); page_no += 1; c.showPage()
    _bm("thanks", "Thank You")
    page_thanks(c, data, page_no); c.showPage()

    c.save()
    if TRANSITIONS:
        _add_transitions(out_path)
    return out_path


if __name__ == "__main__":
    out = build(out_path=sys.argv[1] if len(sys.argv) > 1 else None)
    print("written:", out)
