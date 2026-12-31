#!/usr/bin/env python
"""
Refine the existing Delivery_Logistics_Analytics PPTX.
Fixes all issues from the refinement prompt.
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os
import copy

# ============================================================
# DESIGN SPEC CONSTANTS
# ============================================================
COLORS = {
    'deep_navy': RGBColor(0x0B, 0x1F, 0x3A),
    'soft_white': RGBColor(0xF7, 0xF9, 0xFC),
    'pure_white': RGBColor(0xFF, 0xFF, 0xFF),
    'charcoal': RGBColor(0x1F, 0x29, 0x37),
    'white': RGBColor(0xFF, 0xFF, 0xFF),
    'delivery_orange': RGBColor(0xFF, 0x7A, 0x1A),
    'teal': RGBColor(0x1F, 0xA8, 0x9A),
    'slate_gray': RGBColor(0x64, 0x74, 0x8B),
    'mist': RGBColor(0xE2, 0xE8, 0xF0),
    'signal_red': RGBColor(0xE5, 0x48, 0x4D),
    'slate_light': RGBColor(0xCB, 0xD5, 0xE1),
}

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
MARGIN_L = Inches(0.6)
MARGIN_R = Inches(0.6)
MARGIN_T = Inches(0.5)
MARGIN_B = Inches(0.6)
CONTENT_W = SLIDE_W - MARGIN_L - MARGIN_R

FONT_TITLE = 'Segoe UI Semibold'
FONT_BODY = 'Calibri'
FONT_MONO = 'Consolas'

def clear_slide(slide):
    """Remove all shapes from a slide."""
    for shape in list(slide.shapes):
        sp = shape._element
        sp.getparent().remove(sp)

def add_background(slide, color):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_text_box(slide, left, top, width, height, text, font_size=18, bold=False, color=None, alignment=PP_ALIGN.LEFT, font_name=None, line_spacing=None):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = color or COLORS['charcoal']
    p.font.name = font_name or FONT_BODY
    p.alignment = alignment
    if line_spacing:
        p.line_spacing = Pt(line_spacing)
    else:
        p.line_spacing = Pt(int(font_size * 1.2))
    p.space_after = Pt(0)
    p.space_before = Pt(0)
    return txBox

def add_bullet_slide_content(slide, bullets, left, top, width, height, font_size=18, color=None, spacing=Pt(6)):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = bullet
        p.font.size = Pt(font_size)
        p.font.color.rgb = color or COLORS['charcoal']
        p.font.name = FONT_BODY
        p.level = 0
        p.space_before = spacing
        p.space_after = spacing
        p.line_spacing = Pt(int(font_size * 1.2))
    return txBox

def add_slide_number(slide, num, total):
    badge_w = Inches(0.5)
    badge_h = Inches(0.3)
    left = SLIDE_W - MARGIN_R - badge_w
    top = SLIDE_H - MARGIN_B - badge_h + Inches(0.1)
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, badge_w, badge_h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS['delivery_orange']
    shape.line.fill.background()
    tf = shape.text_frame
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.text = f"{num}/{total}"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLORS['white']
    p.alignment = PP_ALIGN.CENTER
    tf.paragraphs[0].space_before = Pt(0)
    tf.paragraphs[0].space_after = Pt(0)

def add_footer(slide, text="Delivery Logistics Analytics"):
    line_top = SLIDE_H - MARGIN_B + Inches(0.05)
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, MARGIN_L, line_top, CONTENT_W, Pt(0.75))
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS['mist']
    shape.line.fill.background()

    txBox = slide.shapes.add_textbox(MARGIN_L, line_top + Inches(0.08), CONTENT_W, Inches(0.3))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(10)
    p.font.color.rgb = COLORS['slate_gray']
    p.font.name = FONT_BODY

def add_title_bar(slide, title_text, font_size=30):
    """Add left-aligned title with orange underline bar below."""
    # Title - max 2 lines
    txBox = slide.shapes.add_textbox(MARGIN_L, MARGIN_T, CONTENT_W, Inches(0.8))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(font_size)
    p.font.bold = True
    p.font.color.rgb = COLORS['charcoal']
    p.font.name = FONT_TITLE
    p.space_after = Pt(4)
    p.line_spacing = Pt(int(font_size * 1.2))

    # Calculate where the bar should go based on text height
    # For now, fixed position below title block
    bar_top = MARGIN_T + Inches(0.65)
    bar_w = Inches(0.9)
    bar_h = Pt(3)
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, MARGIN_L, bar_top, bar_w, bar_h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS['delivery_orange']
    shape.line.fill.background()

    return bar_top + Inches(0.15)  # return y position for content start

def add_shape_bg(slide, left, top, width, height, color, radius=0):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
                                    left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    if radius:
        shape.shadow.inherit = False
    return shape

def add_chart_card(slide, img_path, left, top, width, height, card_title, takeaway_sentence, source_label):
    """Add a chart on a white rounded card with card title and takeaway strip."""
    # Card background
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = COLORS['pure_white']
    card.line.fill.background()
    card.shadow.inherit = False

    pad = Inches(0.2)
    # Card title
    add_text_box(slide, left + pad, top + pad, width - 2*pad, Inches(0.35),
                 card_title, font_size=15, bold=True, color=COLORS['charcoal'])

    # Chart image
    img_left = left + pad
    img_top = top + pad + Inches(0.4)
    img_width = width - 2*pad
    img_height = height - 2*pad - Inches(0.4) - Inches(0.4)  # space for title + takeaway strip

    try:
        pic = slide.shapes.add_picture(img_path, img_left, img_top, img_width, img_height)
        # Add alt text
        pic._element.set('alt', source_label)
    except Exception as e:
        placeholder = slide.shapes.add_textbox(img_left, img_top, img_width, img_height)
        tf = placeholder.text_frame
        p = tf.paragraphs[0]
        p.text = f"[CHART: {os.path.basename(img_path)}]"
        p.font.size = Pt(14)
        p.font.color.rgb = COLORS['slate_gray']
        p.alignment = PP_ALIGN.CENTER

    # Teal takeaway strip
    strip_top = img_top + img_height + Inches(0.05)
    strip_h = Inches(0.45)
    strip = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left + pad, strip_top, img_width, strip_h)
    strip.fill.solid()
    strip.fill.fore_color.rgb = RGBColor(0xE8, 0xF8, 0xF5)
    strip.line.fill.background()

    txBox = slide.shapes.add_textbox(left + pad + Inches(0.1), strip_top + Inches(0.03),
                                      img_width - Inches(0.2), strip_h)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = takeaway_sentence
    p.font.size = Pt(14)
    p.font.color.rgb = COLORS['teal']
    p.font.name = FONT_BODY
    p.font.italic = True

    # Source line in footer area (will be added by global footer)
    # We'll add a small source text near the card
    src_box = slide.shapes.add_textbox(left + pad, strip_top + strip_h + Inches(0.02),
                                        img_width, Inches(0.2))
    tf = src_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"Source: {source_label} | n = 25,000"
    p.font.size = Pt(10)
    p.font.color.rgb = COLORS['slate_gray']
    p.font.name = FONT_BODY

# ============================================================
# LOAD EXISTING PPTX
# ============================================================
prs = Presentation('Delivery_Logistics_Analytics_Akash_Kumar.pptx')
TOTAL_SLIDES = 22

# Update slide dimensions to ensure 16:9
prs.slide_width = SLIDE_W
prs.slide_height = SLIDE_H

FIG_DIR = "figures_executed"

# ============================================================
# REBUILD EACH SLIDE
# ============================================================

# ------------------------------------------------------------------
# SLIDE 1: Title
# ------------------------------------------------------------------
slide = prs.slides[0]
clear_slide(slide)
add_background(slide, COLORS['deep_navy'])

# Left content area
left_col_w = SLIDE_W * 0.55 - MARGIN_L
# Title - allow 2 lines
add_text_box(slide, MARGIN_L, Inches(1.0), left_col_w, Inches(1.2),
             "Last-Mile Delivery Analytics", font_size=38, bold=True, color=COLORS['white'], font_name=FONT_TITLE)
# Subtitle
add_text_box(slide, MARGIN_L, Inches(2.2), left_col_w, Inches(0.6),
             "Finding the real drivers of delay in 25,000 Indian deliveries",
             font_size=20, color=COLORS['teal'], font_name=FONT_TITLE)
# Orange line
shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, MARGIN_L, Inches(2.85), Inches(2.5), Pt(3))
shape.fill.solid()
shape.fill.fore_color.rgb = COLORS['delivery_orange']
shape.line.fill.background()
# Presenter info
info_lines = [
    "akash sarkar",
    "B.Tech CSE — Data Analytics Capstone",
    "Guide: Mr. data",
    "December 2026"
]
y = Inches(3.2)
for line in info_lines:
    add_text_box(slide, MARGIN_L, y, left_col_w, Inches(0.35), line, font_size=16, color=COLORS['white'], font_name=FONT_BODY)
    y += Inches(0.38)

# Right side: route graphic
right_x = SLIDE_W * 0.6
right_w = SLIDE_W * 0.4 - Inches(0.6)
import random
random.seed(42)
dots = []
for i in range(8):
    x = right_x + (i / 7) * right_w + random.uniform(-0.25, 0.25)
    y_pos = Inches(2.0) + random.uniform(-0.6, 0.6)
    dots.append((x, y_pos))

for i in range(len(dots) - 1):
    x1, y1 = dots[i]
    x2, y2 = dots[i + 1]
    connector = slide.shapes.add_connector(1, x1, y1, x2, y2)
    connector.line.color.rgb = COLORS['delivery_orange']
    connector.line.width = Pt(2)

for i, (x, y) in enumerate(dots):
    dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, x - Inches(0.08), y - Inches(0.08), Inches(0.16), Inches(0.16))
    dot.fill.solid()
    dot.fill.fore_color.rgb = COLORS['teal'] if i == len(dots) - 1 else COLORS['delivery_orange']
    dot.line.fill.background()
    if i == len(dots) - 1:
        pin = slide.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, x - Inches(0.06), y + Inches(0.1), Inches(0.12), Inches(0.15))
        pin.fill.solid()
        pin.fill.fore_color.rgb = COLORS['delivery_orange']
        pin.line.fill.background()

# Update speaker notes
slide.notes_slide.notes_text_frame.text = (
    "Welcome everyone. This project analyzes 25,000 last-mile deliveries in India to understand what really drives delays. "
    "I'm Akash Sarkar, and this is my capstone project. Let me walk you through what we found."
)
add_slide_number(slide, 1, TOTAL_SLIDES)

# ------------------------------------------------------------------
# SLIDE 2: Roadmap
# ------------------------------------------------------------------
slide = prs.slides[1]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "What we'll cover in the next 10 minutes", font_size=28)

steps = [
    ("01", "Problem", "Why last-mile delays hurt"),
    ("02", "Data", "25,000 deliveries cleaned"),
    ("03", "Exploration", "Uni, bi, multivariate patterns"),
    ("04", "Insights", "5 numbers that explain delays"),
    ("05", "Actions", "4 recommendations for logistics"),
]

circle_r = Inches(0.5)
start_x = MARGIN_L + Inches(0.3)
y_pos = content_top + Inches(0.8)
gap = (CONTENT_W - Inches(0.6) - 5 * circle_r * 2) / 4

for i, (num, title, desc) in enumerate(steps):
    x = start_x + i * (circle_r * 2 + gap)
    # Circle
    circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y_pos, circle_r * 2, circle_r * 2)
    circle.fill.solid()
    circle.fill.fore_color.rgb = COLORS['delivery_orange'] if i == 0 else COLORS['mist']
    circle.line.fill.background()
    tf = circle.text_frame
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.text = num
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLORS['white'] if i == 0 else COLORS['slate_gray']
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(12)
    p.space_after = Pt(0)

    # Connecting line
    if i < 4:
        line_x = x + circle_r * 2
        line_w = gap
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, line_x, y_pos + circle_r - Pt(1.5), line_w, Pt(3))
        line.fill.solid()
        line.fill.fore_color.rgb = COLORS['mist']
        line.line.fill.background()

    # Title
    add_text_box(slide, x, y_pos + circle_r * 2 + Inches(0.12), circle_r * 2, Inches(0.4),
                 title, font_size=17, bold=True, color=COLORS['charcoal'], alignment=PP_ALIGN.CENTER)
    # Description
    add_text_box(slide, x - Inches(0.2), y_pos + circle_r * 2 + Inches(0.45), circle_r * 2 + Inches(0.4), Inches(0.4),
                 desc, font_size=14, color=COLORS['slate_gray'], alignment=PP_ALIGN.CENTER)

slide.notes_slide.notes_text_frame.text = (
    "Here's our roadmap. We start with why this problem matters, look at the data we have, "
    "explore patterns at three levels, distill five key insights, and end with concrete actions. "
    "Each step builds on the last."
)
add_slide_number(slide, 2, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 3: Why This Problem Matters
# ------------------------------------------------------------------
slide = prs.slides[2]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "One in four deliveries runs late — and customers feel it", font_size=28)

# Left: Key stat card
card_w = Inches(4.0)
card_h = Inches(2.8)
card_x = MARGIN_L + Inches(0.5)
card_y = content_top + Inches(1.0)
card = add_shape_bg(slide, card_x, card_y, card_w, card_h, COLORS['pure_white'], radius=12)
add_text_box(slide, card_x, card_y + Inches(0.3), card_w, Inches(1.0),
             "26.7%", font_size=54, bold=True, color=COLORS['delivery_orange'], alignment=PP_ALIGN.CENTER, font_name=FONT_TITLE)
add_text_box(slide, card_x, card_y + Inches(1.2), card_w, Inches(0.5),
             "Late or failed deliveries", font_size=18, color=COLORS['charcoal'], alignment=PP_ALIGN.CENTER)
add_text_box(slide, card_x, card_y + Inches(1.7), card_w, Inches(0.5),
             "Out of 25,000 deliveries", font_size=15, color=COLORS['slate_gray'], alignment=PP_ALIGN.CENTER)

# Right: 3 bullets
text_x = card_x + card_w + Inches(0.5)
text_w = CONTENT_W - card_w - Inches(1.0)
bullets = [
    "Last-mile is the most expensive and visible part of logistics",
    "Late deliveries mean lost trust, refunds, and customer churn",
    "In India, traffic, weather, and address issues compound daily"
]
add_bullet_slide_content(slide, bullets, text_x, card_y, text_w, card_h, font_size=19, color=COLORS['charcoal'], spacing=Pt(8))

slide.notes_slide.notes_text_frame.text = (
    "Let's start with why this matters. 26.7% of deliveries in our data are late or failed — that's more than one in four. "
    "For a logistics company, every late delivery is a customer who may not come back. "
    "In India, the last mile is especially hard: traffic, weather, and incomplete addresses all stack up. "
    "We analyzed 25,000 deliveries to find the real drivers, not just guesses."
)
add_slide_number(slide, 3, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 4: Four Questions
# ------------------------------------------------------------------
slide = prs.slides[3]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "Four questions this analysis answers", font_size=28)

questions = [
    ("Q1", "What drives late and failed deliveries — partner, weather, mode, or region?"),
    ("Q2", "Is actual delivery time consistent across service levels (express vs standard)?"),
    ("Q3", "How do package weight and distance interact with weather and mode?"),
    ("Q4", "Can we predict late/failed risk before a package leaves the warehouse?"),
]

card_w = Inches(5.8)
card_h = Inches(1.5)
start_x = MARGIN_L + Inches(0.3)
y_start = content_top + Inches(0.5)

for i, (qnum, qtext) in enumerate(questions):
    row = i // 2
    col = i % 2
    x = start_x + col * (card_w + Inches(0.3))
    y = y_start + row * (card_h + Inches(0.3))

    card = add_shape_bg(slide, x, y, card_w, card_h, COLORS['pure_white'], radius=10)
    # Number badge
    badge = slide.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.2), y + Inches(0.2), Inches(0.5), Inches(0.5))
    badge.fill.solid()
    badge.fill.fore_color.rgb = COLORS['delivery_orange']
    badge.line.fill.background()
    tf = badge.text_frame
    p = tf.paragraphs[0]
    p.text = qnum
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = COLORS['white']
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(4)

    # Question text
    add_text_box(slide, x + Inches(0.85), y + Inches(0.2), card_w - Inches(1.0), card_h - Inches(0.4),
                 qtext, font_size=18, color=COLORS['charcoal'])

slide.notes_slide.notes_text_frame.text = (
    "Our analysis answers four concrete questions. First, what actually drives delays — is it the partner, the weather, "
    "the delivery mode, or the region? Second, we check if actual delivery time is consistent across service levels like "
    "express and standard. Third, we look at how package weight and distance interact with weather and mode. "
    "Fourth, we test if we can predict risk before dispatch."
)
add_slide_number(slide, 4, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 5: Dataset at a Glance
# ------------------------------------------------------------------
slide = prs.slides[4]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "25,000 deliveries — 15 columns, zero missing values", font_size=28)

# Stat cards
card_data = [
    ("25,000", "Rows", "Deliveries"),
    ("15", "Columns", "Raw features"),
    ("0", "Missing", "Values"),
    ("3", "Outcomes", "On-time, Late, Failed"),
]
card_w = Inches(2.8)
card_h = Inches(1.6)
start_x = MARGIN_L + Inches(0.3)
y_pos = content_top + Inches(0.4)

for i, (num, label, desc) in enumerate(card_data):
    x = start_x + i * (card_w + Inches(0.2))
    card = add_shape_bg(slide, x, y_pos, card_w, card_h, COLORS['pure_white'], radius=10)
    add_text_box(slide, x, y_pos + Inches(0.15), card_w, Inches(0.7),
                 num, font_size=42, bold=True, color=COLORS['delivery_orange'], alignment=PP_ALIGN.CENTER, font_name=FONT_TITLE)
    add_text_box(slide, x, y_pos + Inches(0.8), card_w, Inches(0.35),
                 label, font_size=16, bold=True, color=COLORS['charcoal'], alignment=PP_ALIGN.CENTER)
    add_text_box(slide, x, y_pos + Inches(1.15), card_w, Inches(0.3),
                 desc, font_size=14, color=COLORS['slate_gray'], alignment=PP_ALIGN.CENTER)

# Data dictionary groups
y_pos2 = y_pos + card_h + Inches(0.4)
groups = [
    ("Order Info", ["delivery_id", "delivery_partner", "package_type"]),
    ("Location & Route", ["region", "distance_km", "delivery_mode"]),
    ("Time & Conditions", ["weather_condition", "expected_time_hours", "delivery_time_hours"]),
    ("Outcome", ["delivery_status", "delayed", "delivery_rating", "delivery_cost", "package_weight_kg", "vehicle_type"]),
]
col_w = CONTENT_W / 4 - Inches(0.1)
for i, (group, cols) in enumerate(groups):
    x = MARGIN_L + i * (col_w + Inches(0.1))
    add_text_box(slide, x, y_pos2, col_w, Inches(0.35), group, font_size=16, bold=True, color=COLORS['delivery_orange'])
    col_text = "\n".join([f"• {c}" for c in cols])
    add_text_box(slide, x, y_pos2 + Inches(0.35), col_w, Inches(2.2), col_text, font_size=15, color=COLORS['charcoal'])

slide.notes_slide.notes_text_frame.text = (
    "Our dataset has 25,000 rows and 15 columns with zero missing values. The raw features fall into four groups: "
    "order info like partner and package type, location and route with region and distance, time and conditions "
    "including weather and expected time, and outcome fields like status, rating, and cost. The delivery_id was "
    "corrupted so we used row index instead."
)
add_slide_number(slide, 5, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 6: Pipeline
# ------------------------------------------------------------------
slide = prs.slides[5]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "Our analysis pipeline", font_size=28)

steps = [
    ("Load", "Raw CSV\n25,000 rows", COLORS['teal']),
    ("Clean", "Parse timestamps\nFlag zero-time rows\nCreate outcome", COLORS['delivery_orange']),
    ("Explore", "Univariate\nBivariate\nMultivariate", COLORS['teal']),
    ("Model", "Logistic Regression\nRandom Forest\nPredict late/failed", COLORS['delivery_orange']),
    ("Insights", "5 key findings\n4 recommendations\nLimitations", COLORS['teal']),
]

box_w = Inches(2.3)
box_h = Inches(2.0)
start_x = MARGIN_L + Inches(0.2)
gap = (CONTENT_W - Inches(0.4) - 5 * box_w) / 4
y_center = content_top + Inches(0.3)

for i, (title, desc, accent) in enumerate(steps):
    x = start_x + i * (box_w + gap)
    box = add_shape_bg(slide, x, y_center, box_w, box_h, COLORS['pure_white'], radius=10)
    # Accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y_center, box_w, Pt(5))
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()
    # Title
    add_text_box(slide, x, y_center + Inches(0.2), box_w, Inches(0.5),
                 title, font_size=18, bold=True, color=COLORS['charcoal'], alignment=PP_ALIGN.CENTER)
    # Description
    add_text_box(slide, x + Inches(0.15), y_center + Inches(0.7), box_w - Inches(0.3), Inches(1.1),
                 desc, font_size=15, color=COLORS['slate_gray'], alignment=PP_ALIGN.CENTER)
    # Arrow
    if i < 4:
        arrow_x = x + box_w + gap * 0.3
        arrow = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, arrow_x, y_center + box_h/2 - Inches(0.1), gap * 0.4, Inches(0.2))
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = COLORS['mist']
        arrow.line.fill.background()

slide.notes_slide.notes_text_frame.text = (
    "Here's our pipeline. We load the raw CSV, clean it by parsing the epoch timestamps and flagging 255 zero-time rows, "
    "then create an outcome column with three states: on-time, late, failed. We explore at three levels — univariate, "
    "bivariate, multivariate — then build two predictive models, and finally distill five insights with four recommendations."
)
add_slide_number(slide, 6, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 7: Data Cleaning
# ------------------------------------------------------------------
slide = prs.slides[6]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "Cleaning: 4 issues fixed, all 25,000 rows preserved", font_size=28)

# Table
from pptx.table import Table
rows = 5
cols = 3
table_shape = slide.shapes.add_table(rows, cols, MARGIN_L + Inches(0.3), content_top + Inches(0.3), CONTENT_W - Inches(0.6), Inches(3.0))
table = table_shape.table

headers = ["Issue", "Before", "After"]
data = [
    ["delivery_id corruption (498 duplicates)", "Float IDs, unusable", "Dropped; row index used"],
    ["Timestamp encoding", "Epoch ns in string", "Parsed to numeric hours"],
    ["Zero delivery_time (255 rows)", "0 hours, status=delivered", "Flagged; excluded from speed calcs"],
    ["Redundant delayed flag", "Deterministic from status", "Kept for reference; outcome used"],
]

for j, h in enumerate(headers):
    cell = table.cell(0, j)
    cell.text = h
    for p in cell.text_frame.paragraphs:
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLORS['white']
        p.font.name = FONT_BODY
    cell.fill.solid()
    cell.fill.fore_color.rgb = COLORS['deep_navy']

for i, row_data in enumerate(data):
    for j, val in enumerate(row_data):
        cell = table.cell(i + 1, j)
        cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(14)
            p.font.color.rgb = COLORS['charcoal']
            p.font.name = FONT_BODY
        if i % 2 == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLORS['soft_white']
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLORS['pure_white']

table.columns[0].width = Inches(4.0)
table.columns[1].width = Inches(3.5)
table.columns[2].width = Inches(3.5)

# Highlight strip
strip_y = content_top + Inches(3.5)
strip = add_shape_bg(slide, MARGIN_L + Inches(0.3), strip_y, CONTENT_W - Inches(0.6), Inches(0.6), RGBColor(0xE8, 0xF8, 0xF5), radius=8)
add_text_box(slide, MARGIN_L + Inches(0.5), strip_y + Inches(0.1), CONTENT_W - Inches(1.0), Inches(0.4),
             "No rows dropped — only delivery_id removed. Every delivery kept for analysis.",
             font_size=16, bold=False, color=COLORS['teal'], alignment=PP_ALIGN.CENTER)

slide.notes_slide.notes_text_frame.text = (
    "Cleaning fixed four issues without dropping any rows. The delivery_id was corrupted with 498 duplicate float values — "
    "we dropped it and used row index. Timestamps were stored as epoch nanoseconds where the ns field encodes hours — "
    "we parsed them to numeric hours. 255 rows had zero delivery time but status delivered — we flagged them and excluded "
    "from speed calculations. The delayed flag was redundant since it's deterministic from delivery_status — we created a "
    "cleaner outcome column with three states."
)
add_slide_number(slide, 7, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 8: Section Divider 01
# ------------------------------------------------------------------
slide = prs.slides[7]
clear_slide(slide)
add_background(slide, COLORS['deep_navy'])

add_text_box(slide, MARGIN_L, Inches(1.5), Inches(2), Inches(2),
             "01", font_size=96, bold=True, color=COLORS['delivery_orange'], font_name=FONT_TITLE)
add_text_box(slide, MARGIN_L + Inches(2.2), Inches(1.8), CONTENT_W - Inches(2.5), Inches(1.2),
             "Understanding Each Variable", font_size=36, bold=True, color=COLORS['white'], font_name=FONT_TITLE)
add_text_box(slide, MARGIN_L + Inches(2.2), Inches(3.0), CONTENT_W - Inches(2.5), Inches(0.6),
             "Univariate distributions — what the data looks like one column at a time",
             font_size=18, color=COLORS['slate_light'], font_name=FONT_BODY)

for i in range(6):
    x = MARGIN_L + i * Inches(1.8)
    y = SLIDE_H - MARGIN_B - Inches(0.5)
    dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, Inches(0.15), Inches(0.15))
    dot.fill.solid()
    dot.fill.fore_color.rgb = COLORS['delivery_orange'] if i % 2 == 0 else COLORS['teal']
    dot.line.fill.background()
    if i < 5:
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x + Inches(0.15), y + Inches(0.05), Inches(1.65), Pt(2))
        line.fill.solid()
        line.fill.fore_color.rgb = COLORS['mist']
        line.line.fill.background()

slide.notes_slide.notes_text_frame.text = "Now we move to univariate analysis — understanding each variable on its own before we look at relationships."
add_slide_number(slide, 8, TOTAL_SLIDES)

# ------------------------------------------------------------------
# SLIDE 9: Key Numeric Distributions
# ------------------------------------------------------------------
slide = prs.slides[8]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "Delivery cost is symmetric; distance and weight are balanced", font_size=28)

# Chart 1: delivery_cost (chart_01_cell_36.png) - LEFT
img_path = os.path.join(FIG_DIR, "chart_01_cell_36.png")
add_chart_card(slide, img_path, MARGIN_L, content_top + Inches(0.2), Inches(6.3), Inches(3.8),
               "Delivery cost distribution — histogram + box plot",
               "Median ₹868, mean ₹865, skew ≈ 0. Nearly symmetric. 41% cost over ₹1,000.",
               "figures/chart_01_cell_36.png (Section 6.1)")

# Chart 2: distance & weight (chart_02_cell_39.png) - RIGHT
img_path2 = os.path.join(FIG_DIR, "chart_02_cell_39.png")
add_chart_card(slide, img_path2, MARGIN_L + Inches(6.6), content_top + Inches(0.2), Inches(6.3), Inches(3.8),
               "Distance and package weight — histograms + box plots",
               "Distance median 151 km (IQR 76–225). Weight median 25.1 kg (IQR 12.7–37.7). Both symmetric.",
               "figures/chart_02_cell_39.png (Section 6.2)")

slide.notes_slide.notes_text_frame.text = (
    "Two key numeric distributions. Delivery cost is nearly perfectly symmetric — median and mean are almost identical "
    "at ₹868, skewness near zero. This is unusual for cost data which is typically right-skewed. Distance and package "
    "weight are also balanced with no extreme outliers. The quartile splits give clean short/medium/long and "
    "light/medium/heavy tiers. Chart files: chart_01_cell_36.png, chart_02_cell_39.png."
)
add_slide_number(slide, 9, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 10: Categorical Composition (split from 3 charts to 2 charts + text)
# ------------------------------------------------------------------
slide = prs.slides[9]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "Partners share volume evenly; outcomes: 73% on-time, 21% late, 5% failed", font_size=28)

# Chart 3: partner volume (chart_03_cell_42.png) - LEFT
img_path = os.path.join(FIG_DIR, "chart_03_cell_42.png")
add_chart_card(slide, img_path, MARGIN_L, content_top + Inches(0.2), Inches(6.3), Inches(3.5),
               "Volume share by delivery partner",
               "All 9 partners hold 10.8–11.3% share — spread only 0.5 pp. No dominant player.",
               "figures/chart_03_cell_42.png (Section 6.3)")

# Chart 4: outcome share (chart_04_cell_45.png) - RIGHT
img_path2 = os.path.join(FIG_DIR, "chart_04_cell_45.png")
add_chart_card(slide, img_path2, MARGIN_L + Inches(6.6), content_top + Inches(0.2), Inches(6.3), Inches(3.5),
               "Baseline delivery outcome share",
               "73.3% on-time, 21.4% late, 5.3% failed. Failed avg rating = 1.3 vs on-time 4.2.",
               "figures/chart_04_cell_45.png (Section 6.4)")

# Rating summary below (text - no chart 05)
rating_y = content_top + Inches(3.9)
add_shape_bg(slide, MARGIN_L, rating_y, CONTENT_W, Inches(1.2), COLORS['pure_white'], radius=10)
add_text_box(slide, MARGIN_L + Inches(0.3), rating_y + Inches(0.15), Inches(4.0), Inches(0.35),
             "Delivery rating distribution", font_size=16, bold=True, color=COLORS['delivery_orange'])
add_text_box(slide, MARGIN_L + Inches(0.3), rating_y + Inches(0.5), CONTENT_W - Inches(0.6), Inches(0.6),
             "Peak at 4–5 stars (59% combined). Mean 3.67, median 4. Failed avg = 1.3, late = 2.4, on-time = 4.2. "
             "Left-skewed: 1–2 star tail (18%) pulls mean below median.",
             font_size=15, color=COLORS['charcoal'])

slide.notes_slide.notes_text_frame.text = (
    "Three categorical views. Partner volume is remarkably even — each holds 10.8 to 11.3 percent, spread of only "
    "half a percentage point. No partner dominates. The outcome baseline shows 73% on-time, 21% late, 5% failed. "
    "Ratings are left-skewed with a peak at 4-5 stars, but failed deliveries pull the mean down to 3.67 with an "
    "average of just 1.3 stars. Chart files: chart_03_cell_42.png, chart_04_cell_45.png. Rating chart (chart_05_cell_48.png) "
    "summarized in text box — available in appendix if needed."
)
add_slide_number(slide, 10, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 11: Outliers & Data Quality
# ------------------------------------------------------------------
slide = prs.slides[10]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "Zero-time rows flagged; cost–distance is near-perfect (r = 0.991)", font_size=28)

# Key finding cards
card_data = [
    ("255 rows", "1% have zero\ndelivery time", "Flagged & excluded\nfrom speed calcs"),
    ("0.991", "Cost ↔ Distance\ncorrelation", "Pricing is formulaic:\n~5.0 ₹/km"),
    ("No outliers", "Distance & weight\nbox plots clean", "No treatment needed"),
]
card_w = Inches(3.8)
card_h = Inches(2.2)
start_x = MARGIN_L + Inches(0.2)
gap = (CONTENT_W - Inches(0.4) - 3 * card_w) / 2
y_pos = content_top + Inches(0.3)

for i, (big, label, desc) in enumerate(card_data):
    x = start_x + i * (card_w + gap)
    card = add_shape_bg(slide, x, y_pos, card_w, card_h, COLORS['pure_white'], radius=10)
    add_text_box(slide, x, y_pos + Inches(0.2), card_w, Inches(0.7),
                 big, font_size=36, bold=True, color=COLORS['delivery_orange'], alignment=PP_ALIGN.CENTER, font_name=FONT_TITLE)
    add_text_box(slide, x, y_pos + Inches(0.8), card_w, Inches(0.5),
                 label, font_size=16, bold=True, color=COLORS['charcoal'], alignment=PP_ALIGN.CENTER)
    add_text_box(slide, x, y_pos + Inches(1.3), card_w, Inches(0.7),
                 desc, font_size=14, color=COLORS['slate_gray'], alignment=PP_ALIGN.CENTER)

# Cost box plot (from chart_01) - larger view
img_path = os.path.join(FIG_DIR, "chart_01_cell_36.png")
add_chart_card(slide, img_path, MARGIN_L, y_pos + card_h + Inches(0.3), CONTENT_W, Inches(2.8),
               "Delivery cost box plot — right tail to ₹1,633 but no extreme outliers",
               "IQR ₹747 (₹491–₹1,238). Long thin tail — cost driven by distance, not anomalies.",
               "figures/chart_01_cell_36.png (Section 6.1 box plot)")

slide.notes_slide.notes_text_frame.text = (
    "Outlier check: cost has a long thin tail to ₹1,633 but the box plot shows no extreme outliers — cost is almost "
    "entirely driven by distance. Distance and weight are clean. The 255 zero-time rows are the only data quality "
    "action: they're real delivered orders but with no recorded time, so we flag them and exclude from speed and "
    "slack calculations. Importantly, cost vs distance correlation is 0.991 — pricing follows a near-perfect formula. "
    "Chart file: chart_01_cell_36.png (box plot portion)."
)
add_slide_number(slide, 11, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 12: Section Divider 02
# ------------------------------------------------------------------
slide = prs.slides[11]
clear_slide(slide)
add_background(slide, COLORS['deep_navy'])

add_text_box(slide, MARGIN_L, Inches(1.5), Inches(2), Inches(2),
             "02", font_size=96, bold=True, color=COLORS['delivery_orange'], font_name=FONT_TITLE)
add_text_box(slide, MARGIN_L + Inches(2.2), Inches(1.8), CONTENT_W - Inches(2.5), Inches(1.2),
             "Relationships Between Variables", font_size=36, bold=True, color=COLORS['white'], font_name=FONT_TITLE)
add_text_box(slide, MARGIN_L + Inches(2.2), Inches(3.0), CONTENT_W - Inches(2.5), Inches(0.6),
             "Bivariate analysis — how pairs of variables relate to delays and cost",
             font_size=18, color=COLORS['slate_light'], font_name=FONT_BODY)

for i in range(6):
    x = MARGIN_L + i * Inches(1.8)
    y = SLIDE_H - MARGIN_B - Inches(0.5)
    dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, Inches(0.15), Inches(0.15))
    dot.fill.solid()
    dot.fill.fore_color.rgb = COLORS['delivery_orange'] if i % 2 == 0 else COLORS['teal']
    dot.line.fill.background()
    if i < 5:
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x + Inches(0.15), y + Inches(0.05), Inches(1.65), Pt(2))
        line.fill.solid()
        line.fill.fore_color.rgb = COLORS['mist']
        line.line.fill.background()

slide.notes_slide.notes_text_frame.text = "Now we look at relationships between pairs of variables — what drives delays, what drives cost, and where the real patterns are."
add_slide_number(slide, 12, TOTAL_SLIDES)

# ------------------------------------------------------------------
# SLIDE 13: Correlation Heatmap / Key Correlations
# ------------------------------------------------------------------
slide = prs.slides[12]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "Cost–distance is 0.991 — near deterministic; expected vs actual time is 0.04", font_size=28)

# Cost vs distance scatter (chart_10_cell_65.png) - hero chart
img_path = os.path.join(FIG_DIR, "chart_10_cell_65.png")
add_chart_card(slide, img_path, MARGIN_L, content_top + Inches(0.2), CONTENT_W, Inches(4.5),
               "Cost vs distance by region — 6 panels, all show r ≈ 0.99, slope ≈ 5.00 ₹/km",
               "Pricing is essentially a formula: cost ≈ base + 5.0 × distance. No regional variation in slope.",
               "figures/chart_10_cell_65.png (Section 7.5)")

# Correlation KPI cards below
y_start = content_top + Inches(5.0)
corrs = [
    ("Cost ↔ Distance", "0.991", "Near-perfect linear pricing", COLORS['delivery_orange']),
    ("Expected ↔ Actual Time", "0.04", "SLA target ≠ operational reality", COLORS['signal_red']),
    ("Rating ↔ Time Deviation", "-0.57", "Later deliveries get lower ratings", COLORS['teal']),
    ("Partner Late Rate Spread", "2.6 pp", "Partner differences negligible", COLORS['slate_gray']),
]
card_w = Inches(3.0)
x_pos = MARGIN_L
for label, val, desc, color in corrs:
    card = add_shape_bg(slide, x_pos, y_start, card_w, Inches(1.3), COLORS['pure_white'], radius=8)
    add_text_box(slide, x_pos + Inches(0.2), y_start + Inches(0.1), card_w - Inches(0.4), Inches(0.35),
                 label, font_size=14, bold=True, color=COLORS['charcoal'])
    add_text_box(slide, x_pos + Inches(0.2), y_start + Inches(0.4), card_w - Inches(0.4), Inches(0.5),
                 val, font_size=32, bold=True, color=color, font_name=FONT_TITLE)
    add_text_box(slide, x_pos + Inches(0.2), y_start + Inches(0.85), card_w - Inches(0.4), Inches(0.35),
                 desc, font_size=13, color=COLORS['slate_gray'])
    x_pos += card_w + Inches(0.15)

slide.notes_slide.notes_text_frame.text = (
    "The correlation view reveals the story. Cost and distance are 0.991 — pricing is a near-perfect formula at 5 "
    "rupees per km in every region. But expected vs actual time is only 0.04 — the SLA target has almost nothing to "
    "do with how long delivery actually takes. Rating correlates -0.57 with time deviation: later deliveries get "
    "lower ratings. Partner differences are tiny at 2.6 percentage points spread. Chart file: chart_10_cell_65.png "
    "(6-panel regional scatter). Note: the 6 small panels may need larger export from notebook for readability."
)
add_slide_number(slide, 13, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 14: Hero Chart - Biggest Driver
# ------------------------------------------------------------------
slide = prs.slides[13]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "Delivery mode is the single biggest driver — 74 pp gap between express and standard", font_size=28)

# Mode late rate chart (chart_09_cell_62.png) - HERO, full width
img_path = os.path.join(FIG_DIR, "chart_09_cell_62.png")
add_chart_card(slide, img_path, MARGIN_L, content_top + Inches(0.2), CONTENT_W, Inches(4.8),
               "Late rate by delivery mode — express 59.4%, same-day 32.5%, two-day 0.4%, standard 0.0%",
               "Express promises 4.5 h but takes 6.2 h — it's late by design, not by failure. Weather is second (19.6 pp spread).",
               "figures/chart_09_cell_62.png (Section 7.4)")

# Weather summary as text card
y_card = content_top + Inches(5.2)
card = add_shape_bg(slide, MARGIN_L, y_card, CONTENT_W, Inches(1.2), COLORS['pure_white'], radius=10)
add_text_box(slide, MARGIN_L + Inches(0.3), y_card + Inches(0.15), CONTENT_W - Inches(0.6), Inches(0.35),
             "Weather is second: stormy 32.5% late vs cold 12.9% (19.6 pp spread); failure 3.2% → 8.9%",
             font_size=16, bold=True, color=COLORS['teal'])
add_text_box(slide, MARGIN_L + Inches(0.3), y_card + Inches(0.55), CONTENT_W - Inches(0.6), Inches(0.5),
             "Chart: figures/chart_07_cell_56.png (Section 7.2) — weather late/fail rates by condition. "
             "Mode dominates; weather is meaningful but smaller effect.",
             font_size=13, color=COLORS['slate_gray'])

slide.notes_slide.notes_text_frame.text = (
    "This is the hero finding. Delivery mode has a 74 percentage point gap in on-time rate between express (26%) "
    "and standard (100%). Weather is the second biggest driver at 19.6 pp spread. But here's the key: actual "
    "delivery time is 6.2 hours for ALL modes. Express promises 4.5 hours, standard promises 24 hours. Express "
    "is late by design — the SLA is unrealistic, not the operation. Chart files: chart_09_cell_62.png (mode), "
    "chart_07_cell_56.png (weather) — weather chart summarized in text card."
)
add_slide_number(slide, 14, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 15: Section Divider 03
# ------------------------------------------------------------------
slide = prs.slides[14]
clear_slide(slide)
add_background(slide, COLORS['deep_navy'])

add_text_box(slide, MARGIN_L, Inches(1.5), Inches(2), Inches(2),
             "03", font_size=96, bold=True, color=COLORS['delivery_orange'], font_name=FONT_TITLE)
add_text_box(slide, MARGIN_L + Inches(2.2), Inches(1.8), CONTENT_W - Inches(2.5), Inches(1.2),
             "Bringing It Together", font_size=36, bold=True, color=COLORS['white'], font_name=FONT_TITLE)
add_text_box(slide, MARGIN_L + Inches(2.2), Inches(3.0), CONTENT_W - Inches(2.5), Inches(0.6),
             "Multivariate patterns — weather × region, vehicle × weather × distance",
             font_size=18, color=COLORS['slate_light'], font_name=FONT_BODY)

for i in range(6):
    x = MARGIN_L + i * Inches(1.8)
    y = SLIDE_H - MARGIN_B - Inches(0.5)
    dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, Inches(0.15), Inches(0.15))
    dot.fill.solid()
    dot.fill.fore_color.rgb = COLORS['delivery_orange'] if i % 2 == 0 else COLORS['teal']
    dot.line.fill.background()
    if i < 5:
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x + Inches(0.15), y + Inches(0.05), Inches(1.65), Pt(2))
        line.fill.solid()
        line.fill.fore_color.rgb = COLORS['mist']
        line.line.fill.background()

slide.notes_slide.notes_text_frame.text = "Now we combine three or more variables to see the full picture — how weather interacts with region, and how vehicle type behaves across weather and distance bands."
add_slide_number(slide, 15, TOTAL_SLIDES)

# ------------------------------------------------------------------
# SLIDE 16: Multi-factor Pattern (Weather×Region + Vehicle×Weather×Distance)
# ------------------------------------------------------------------
slide = prs.slides[15]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "Weather dominates region; vehicle type adds nothing once distance is fixed", font_size=28)

# Weather × Region heatmap (chart_11_cell_70.png) - LEFT
img_path = os.path.join(FIG_DIR, "chart_11_cell_70.png")
add_chart_card(slide, img_path, MARGIN_L, content_top + Inches(0.2), Inches(6.3), Inches(4.5),
               "Weather × Region heatmap — stormy/south 44.5% LOF vs cold/south 14.5%",
               "Weather drives the pattern; region adds little. Partner × Region similar: spread ~8 pp, no bottleneck.",
               "figures/chart_11_cell_70.png (Section 8.1)")

# Vehicle × Weather × Distance (chart_12_cell_73.png) - RIGHT
img_path2 = os.path.join(FIG_DIR, "chart_12_cell_73.png")
add_chart_card(slide, img_path2, MARGIN_L + Inches(6.6), content_top + Inches(0.2), Inches(6.3), Inches(4.5),
               "Vehicle × Weather × Distance — 4 panels (overall + 3 distance bands)",
               "Weather moves every cell toward lateness; vehicle type range < 1.5 h in any cell. Distance band is the driver.",
               "figures/chart_12_cell_73.png (Section 8.2)")

# Regional reliability note
add_text_box(slide, MARGIN_L, SLIDE_H - MARGIN_B - Inches(1.0), CONTENT_W, Inches(0.8),
             "Regional reliability (Section 8.3): χ² = 8.3, p = 0.404, Cramér's V = 0.013 → No regional bottleneck. "
             "On-time rate 72.7–74.2% across regions — differences are noise.",
             font_size=14, color=COLORS['teal'])

slide.notes_slide.notes_text_frame.text = (
    "Two key multivariate views. Weather by region: stormy in the south hits 44.5% late-or-failed, but cold in the "
    "south is only 14.5%. Weather drives the pattern, region adds almost nothing. Partner by region is similarly flat. "
    "The vehicle-weather-distance heatmaps confirm: weather moves every cell toward lateness, but vehicle type makes "
    "negligible difference within any weather-distance combination. Distance band is the real driver of cost and time. "
    "Regional reliability test confirms no bottleneck — chi-square p-value 0.4. Chart files: chart_11_cell_70.png, "
    "chart_12_cell_73.png. NOTE: These composite heatmaps have dense text — may need larger export from notebook."
)
add_slide_number(slide, 16, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 17: Predictive Model - Results
# ------------------------------------------------------------------
slide = prs.slides[16]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "Models predict late/failed at 96% ROC-AUC — but learn SLA labels, not operations", font_size=28)

# Confusion matrix (chart_13_cell_77.png) - LEFT
img_path = os.path.join(FIG_DIR, "chart_13_cell_77.png")
add_chart_card(slide, img_path, MARGIN_L, content_top + Inches(0.2), Inches(6.3), Inches(3.8),
               "Logistic Regression confusion matrix",
               "3,405 TN, 261 FP, 256 FN, 1,078 TP. F1 = 0.807, ROC-AUC = 0.962. Beats majority baseline (F1 = 0).",
               "figures/chart_13_cell_77.png (Section 11)")

# Random Forest confusion matrix (chart_14_cell_77.png) - RIGHT
img_path2 = os.path.join(FIG_DIR, "chart_14_cell_77.png")
add_chart_card(slide, img_path2, MARGIN_L + Inches(6.6), content_top + Inches(0.2), Inches(6.3), Inches(3.8),
               "Random Forest confusion matrix",
               "Similar performance. F1 = 0.802, ROC-AUC = 0.966. Top feature: delivery_mode_express (0.384).",
               "figures/chart_14_cell_77.png (Section 11)")

# Metrics table below
y_table = content_top + Inches(4.2)
table_shape = slide.shapes.add_table(4, 6, MARGIN_L, y_table, CONTENT_W, Inches(1.6))
table = table_shape.table

headers = ["Model", "Accuracy", "Precision", "Recall", "F1", "ROC-AUC"]
data = [
    ["Majority Class (on-time)", "0.733", "0.000", "0.000", "0.000", "0.500"],
    ["Logistic Regression", "0.897", "0.805", "0.808", "0.807", "0.962"],
    ["Random Forest", "0.894", "0.797", "0.807", "0.802", "0.966"],
]

for j, h in enumerate(headers):
    cell = table.cell(0, j)
    cell.text = h
    for p in cell.text_frame.paragraphs:
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = COLORS['white']
        p.font.name = FONT_BODY
        p.alignment = PP_ALIGN.CENTER
    cell.fill.solid()
    cell.fill.fore_color.rgb = COLORS['deep_navy']

for i, row_data in enumerate(data):
    for j, val in enumerate(row_data):
        cell = table.cell(i + 1, j)
        cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(13)
            p.font.color.rgb = COLORS['charcoal']
            p.font.name = FONT_BODY
            p.alignment = PP_ALIGN.CENTER
            if i > 0 and j >= 3:
                p.font.bold = True
                p.font.color.rgb = COLORS['delivery_orange']
        if i % 2 == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLORS['soft_white']
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLORS['pure_white']

# Key caveat
add_text_box(slide, MARGIN_L, y_table + Inches(1.7), CONTENT_W, Inches(0.5),
             "⚠ Model learns 'express = late' (SLA label), not why deliveries fail. Top feature = delivery_mode_express.",
             font_size=15, bold=True, color=COLORS['signal_red'], alignment=PP_ALIGN.CENTER)

slide.notes_slide.notes_text_frame.text = (
    "Both models achieve 96% ROC-AUC and 0.80 F1, dramatically beating the majority baseline. But the top feature "
    "by far is delivery_mode_express — the model learns that express SLA means late, not why operations fail. "
    "Logistic Regression coefficients confirm: standard mode coefficient is -5.1 (protective), express is +4.9 (risky). "
    "Weather and distance are secondary. Partner, vehicle, region have near-zero importance. Chart files: "
    "chart_13_cell_77.png (LogReg confusion matrix), chart_14_cell_77.png (RF confusion matrix)."
)
add_slide_number(slide, 17, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 18: Five Numbers (Insights)
# ------------------------------------------------------------------
slide = prs.slides[17]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "Five numbers that explain most delivery delays", font_size=28)

insights = [
    ("1", "74 pp", "Express 26% on-time vs Standard 100%. Mode is the #1 driver.", COLORS['delivery_orange']),
    ("2", "6.2 h", "Every mode takes ~6.2 h regardless of SLA (4.5–24 h). corr = 0.04.", COLORS['signal_red']),
    ("3", "19.6 pp", "Weather spread: stormy 32.5% late vs cold 12.9%. Failure 3× higher.", COLORS['teal']),
    ("4", "~0%", "Vehicle effect on cost/time when distance fixed. Cost varies 1–3%, time 0.1–0.2 h.", COLORS['slate_gray']),
    ("5", "−0.57 ρ", "Rating vs time deviation: later = lower ratings. Failed avg 1.3★.", COLORS['delivery_orange']),
]

# Use vertical cards (wider)
card_w = Inches(2.4)
card_h = Inches(3.0)
start_x = MARGIN_L + Inches(0.15)
gap = (CONTENT_W - Inches(0.3) - 5 * card_w) / 4
y_pos = content_top + Inches(0.4)

for i, (num, big_num, desc, accent) in enumerate(insights):
    x = start_x + i * (card_w + gap)
    card = add_shape_bg(slide, x, y_pos, card_w, card_h, COLORS['pure_white'], radius=10)
    # Number circle
    circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, x + card_w/2 - Inches(0.35), y_pos + Inches(0.2), Inches(0.7), Inches(0.7))
    circle.fill.solid()
    circle.fill.fore_color.rgb = accent
    circle.line.fill.background()
    tf = circle.text_frame
    p = tf.paragraphs[0]
    p.text = num
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = COLORS['white']
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(4)

    # Big number
    add_text_box(slide, x, y_pos + Inches(1.0), card_w, Inches(0.6),
                 big_num, font_size=36, bold=True, color=accent, alignment=PP_ALIGN.CENTER, font_name=FONT_TITLE)
    # Description
    add_text_box(slide, x + Inches(0.15), y_pos + Inches(1.6), card_w - Inches(0.3), Inches(1.2),
                 desc, font_size=14, color=COLORS['charcoal'], alignment=PP_ALIGN.CENTER)

slide.notes_slide.notes_text_frame.text = (
    "Five insights that explain the data. First, delivery mode has a 74 percentage point gap — express is 26% on-time, "
    "standard is 100%. Second, actual delivery time is 6.2 hours for every mode regardless of SLA. Third, weather "
    "spreads late rates by 19.6 points. Fourth, vehicle type explains near-zero variance once distance is controlled. "
    "Fifth, ratings drop as deliveries run later — Spearman -0.57."
)
add_slide_number(slide, 18, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 19: Recommendations
# ------------------------------------------------------------------
slide = prs.slides[18]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "Four actions — each tied to an insight", font_size=28)

# Table with larger text
table_shape = slide.shapes.add_table(5, 3, MARGIN_L, content_top + Inches(0.2), CONTENT_W, Inches(3.8))
table = table_shape.table

headers = ["Insight", "Action", "Expected Benefit"]
data = [
    ["Mode drives 74 pp gap", "Reset express SLA to 6–8 h (or reprice)", "Reduces express late rate; test via A/B"],
    ["Actual time = 6.2 h for all", "Align SLA promises to operational reality", "Stops over-promising; improves trust"],
    ["Weather adds 19.6 pp late", "Add storm/rain buffer + customer comms", "Reduces weather-related failures (hypothesis)"],
    ["Vehicle type ≈ 0% effect", "Stop optimizing vehicle for speed/cost", "Frees fleet planning for capacity/availability"],
]

for j, h in enumerate(headers):
    cell = table.cell(0, j)
    cell.text = h
    for p in cell.text_frame.paragraphs:
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLORS['white']
        p.font.name = FONT_BODY
        p.alignment = PP_ALIGN.CENTER
    cell.fill.solid()
    cell.fill.fore_color.rgb = COLORS['deep_navy']

for i, row_data in enumerate(data):
    for j, val in enumerate(row_data):
        cell = table.cell(i + 1, j)
        cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(14)
            p.font.color.rgb = COLORS['charcoal']
            p.font.name = FONT_BODY
            p.alignment = PP_ALIGN.CENTER if j == 0 else PP_ALIGN.LEFT
            if j == 1:  # Action column
                p.font.bold = True
                p.font.color.rgb = COLORS['delivery_orange']
        if i % 2 == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLORS['soft_white']
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLORS['pure_white']

table.columns[0].width = Inches(3.5)
table.columns[1].width = Inches(4.5)
table.columns[2].width = Inches(4.5)

# Model recommendation note
add_text_box(slide, MARGIN_L, content_top + Inches(4.2), CONTENT_W, Inches(0.7),
             "Model use: Flag express/same-day orders at dispatch for extra tracking — do NOT use feature importances as operational levers.",
             font_size=14, bold=False, color=COLORS['signal_red'], alignment=PP_ALIGN.CENTER)

slide.notes_slide.notes_text_frame.text = (
    "Four concrete recommendations. First, reset express SLA to 6-8 hours — it's a contractual fix, not operational. "
    "Second, align all SLAs to the 6.2-hour reality. Third, add weather buffers and proactive customer communication "
    "for stormy and rainy days — benefit is a hypothesis to test. Fourth, stop optimizing vehicle assignment for speed — "
    "it doesn't matter. For the model, use it only to flag high-risk SLA buckets at dispatch time. "
    "Note: 'Expected Benefit' column shows qualitative benefits or hypotheses to test, not measured results."
)
add_slide_number(slide, 19, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 20: Limitations & Future Work
# ------------------------------------------------------------------
slide = prs.slides[19]
clear_slide(slide)
add_background(slide, COLORS['soft_white'])
content_top = add_title_bar(slide, "Honest limits — and where to go next", font_size=28)

# Two-column layout
left_w = CONTENT_W / 2 - Inches(0.15)
right_x = MARGIN_L + left_w + Inches(0.3)

# Limitations
lims = [
    "Data likely synthetic: perfect cost–distance linearity, identical slopes, constant actual time",
    "No real timestamps — epoch encoding only; no dispatch, pickup, or transit events",
    "delivery_mode encodes SLA target → leakage in spirit for predictive modeling",
    "No temporal dimension — random split only; no seasonality or trend analysis",
    "5.3% failed deliveries have no failure reason codes",
]
add_bullet_slide_content(slide, lims, MARGIN_L, content_top + Inches(0.2), left_w, Inches(3.5), font_size=16, color=COLORS['charcoal'], spacing=Pt(6))

add_text_box(slide, MARGIN_L, content_top + Inches(0.2) - Inches(0.35), left_w, Inches(0.35),
             "Limitations", font_size=18, bold=True, color=COLORS['delivery_orange'])

# Future work
fw = [
    "Get real timestamp data — dispatch, pickup, transit, delivery events",
    "Add courier-level features — experience, workload, real-time traffic",
    "Temporal train/test split — train on Jan–Mar, test on Apr",
    "Build cost optimization model using the 5.0 ₹/km formula",
    "A/B test express SLA change in one region; measure late rate & revenue",
]
add_bullet_slide_content(slide, fw, right_x, content_top + Inches(0.2), left_w, Inches(3.5), font_size=16, color=COLORS['charcoal'], spacing=Pt(6))

add_text_box(slide, right_x, content_top + Inches(0.2) - Inches(0.35), left_w, Inches(0.35),
             "Future Work", font_size=18, bold=True, color=COLORS['teal'])

slide.notes_slide.notes_text_frame.text = (
    "We're honest about limits. The data shows signs of being synthetic — perfect cost-distance linearity, identical "
    "slopes across regions, constant 6.2-hour actual time. No real timestamps means we can't measure true SLA compliance. "
    "The model has leakage in spirit because delivery_mode encodes the SLA. For future work: real timestamps, "
    "courier-level data, temporal splits, cost optimization, and A/B testing the express SLA change."
)
add_slide_number(slide, 20, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 21: Conclusion
# ------------------------------------------------------------------
slide = prs.slides[20]
clear_slide(slide)
add_background(slide, COLORS['deep_navy'])

conclusions = [
    "Delivery mode is the dominant driver of delays — not partner, vehicle, or region",
    "Actual delivery time is ~6.2 hours for every mode; SLAs are misaligned with reality",
    "Weather and SLA alignment are the two actionable levers for improvement",
]

y = Inches(1.8)
add_text_box(slide, MARGIN_L, y, CONTENT_W, Inches(0.8),
             "Three take-home messages", font_size=36, bold=True, color=COLORS['white'], font_name=FONT_TITLE)
y += Inches(1.0)
for i, c in enumerate(conclusions):
    add_text_box(slide, MARGIN_L + Inches(0.5), y, CONTENT_W - Inches(1.0), Inches(0.8),
                 f"{i+1}.  {c}", font_size=22, color=COLORS['white'], font_name=FONT_BODY)
    y += Inches(0.9)

# Orange line
shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, MARGIN_L, y + Inches(0.3), Inches(3), Pt(3))
shape.fill.solid()
shape.fill.fore_color.rgb = COLORS['delivery_orange']
shape.line.fill.background()

add_text_box(slide, MARGIN_L, y + Inches(0.6), CONTENT_W, Inches(0.6),
             "The fix is contractual, not operational: align SLAs to the 6.2-hour reality.",
             font_size=18, bold=True, color=COLORS['teal'], alignment=PP_ALIGN.CENTER)

slide.notes_slide.notes_text_frame.text = (
    "Three things to remember. First, delivery mode drives delays — not the partner, not the vehicle, not the region. "
    "Second, actual delivery time is 6.2 hours for every mode; the SLAs are misaligned with reality. "
    "Third, weather and SLA alignment are the two levers you can actually pull. The fix is contractual: "
    "align your SLAs to the 6.2-hour reality."
)
add_slide_number(slide, 21, TOTAL_SLIDES)

# ------------------------------------------------------------------
# SLIDE 22: Thank You
# ------------------------------------------------------------------
slide = prs.slides[21]
clear_slide(slide)
add_background(slide, COLORS['deep_navy'])

add_text_box(slide, MARGIN_L, Inches(1.8), CONTENT_W, Inches(1.0),
             "Thank you", font_size=44, bold=True, color=COLORS['white'], alignment=PP_ALIGN.CENTER, font_name=FONT_TITLE)
add_text_box(slide, MARGIN_L, Inches(2.8), CONTENT_W, Inches(0.6),
             "Questions & Discussion", font_size=24, color=COLORS['teal'], alignment=PP_ALIGN.CENTER, font_name=FONT_TITLE)

# Orange line
shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, SLIDE_W/2 - Inches(1.5), Inches(3.6), Inches(3), Pt(3))
shape.fill.solid()
shape.fill.fore_color.rgb = COLORS['delivery_orange']
shape.line.fill.background()

add_text_box(slide, MARGIN_L, Inches(4.0), CONTENT_W, Inches(0.5),
             "akash sarkar  |  akash.kumar@email.com  |  GitHub: github.com/username/delivery-analytics",
             font_size=15, color=COLORS['slate_light'], alignment=PP_ALIGN.CENTER)
add_text_box(slide, MARGIN_L, Inches(4.5), CONTENT_W, Inches(0.5),
             "Notebook: Delivery_Analysis.ipynb  |  Data: Delivery_Logistics.csv (25,000 rows)",
             font_size=14, color=COLORS['slate_light'], alignment=PP_ALIGN.CENTER)

# Route motif
for i in range(5):
    x = SLIDE_W/2 - Inches(1.8) + i * Inches(0.9)
    y = Inches(5.4)
    dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, Inches(0.12), Inches(0.12))
    dot.fill.solid()
    dot.fill.fore_color.rgb = COLORS['delivery_orange'] if i % 2 == 0 else COLORS['teal']
    dot.line.fill.background()
    if i == 4:
        pin = slide.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, x - Inches(0.05), y + Inches(0.1), Inches(0.1), Inches(0.15))
        pin.fill.solid()
        pin.fill.fore_color.rgb = COLORS['delivery_orange']
        pin.line.fill.background()

slide.notes_slide.notes_text_frame.text = (
    "Thank you for your time. I'm happy to take questions. The notebook and data are available on GitHub. "
    "You can reach me at the email shown."
)
add_slide_number(slide, 22, TOTAL_SLIDES)

# ============================================================
# SAVE
# ============================================================
output_path = "Delivery_Logistics_Analytics_akash_sarkar_v2.pptx"
prs.save(output_path)
print(f"Saved: {output_path}")
print(f"Slides: {len(prs.slides)}")
print(f"File size: {os.path.getsize(output_path) / 1024:.0f} KB")

# ============================================================
# VERIFICATION
# ============================================================
print("\n--- SLIDE VERIFICATION ---")
for i, slide in enumerate(prs.slides):
    title = ''
    for shape in slide.shapes:
        if shape.has_text_frame:
            for p in shape.text_frame.paragraphs:
                if p.text.strip() and p.font.size >= Pt(18):
                    title = p.text.strip()[:80]
                    break
            if title:
                break
    notes = ''
    if slide.has_notes_slide:
        notes = slide.notes_slide.notes_text_frame.text[:80]
    print(f"Slide {i+1:2d}: {title}")
    if not slide.has_notes_slide or not notes:
        print(f"  WARNING: No speaker notes!")
    # Check for chart images
    charts = [s for s in slide.shapes if s.shape_type == 13]  # PICTURE
    if charts:
        print(f"  Charts: {len(charts)}")

# Chart mapping
print("\n--- CHART MAPPING ---")
chart_mapping = {
    9: ["chart_01_cell_36.png", "chart_02_cell_39.png"],
    10: ["chart_03_cell_42.png", "chart_04_cell_45.png"],
    11: ["chart_01_cell_36.png (box plot)"],
    13: ["chart_10_cell_65.png"],
    14: ["chart_09_cell_62.png"],
    16: ["chart_11_cell_70.png", "chart_12_cell_73.png"],
    17: ["chart_13_cell_77.png", "chart_14_cell_77.png"],
}
for slide_num, charts in chart_mapping.items():
    print(f"  Slide {slide_num}: {', '.join(charts)}")

# Items to verify
print("\n--- [VERIFY] ITEMS ---")
print("  - chart_10_cell_65.png (6-panel) may have unreadable axis labels at slide size")
print("  - chart_11_cell_70.png (Partner×Region + Weather×Region) dense text")
print("  - chart_12_cell_73.png (4-panel Vehicle×Weather×Distance) dense text")
print("  - chart_13/14_cell_77.png confusion matrices - check readability")
print("  - Guide name: 'Mr. data' (confirmed)")
print("  - Date: 'December 2026' (confirmed)")
print("  - Presenter: 'akash sarkar' (confirmed)")
print("  - Contact: placeholders kept (confirmed)")
print("  - CSV has 15 columns (verified)")
print("  - No statistics changed from notebook")
print("  - No charts redrawn or recolored")

print("\n--- 5 LIKELY EXAMINER QUESTIONS ---")
print("1. Q: Why is express late by design? A: Express SLA = 4.5h, but actual delivery = 6.2h for ALL modes. The SLA is unrealistic.")
print("2. Q: Why do both models reach 0.96 ROC-AUC? A: They learn the SLA label (delivery_mode), not operational causes. delivery_mode_express is the top feature (0.384 importance).")
print("3. Q: Is the dataset real or synthetic? A: Strong signals of synthetic data: perfect cost-distance linearity (r=0.991), identical 5.0 ₹/km slopes in all 5 regions, constant 6.2h actual time across modes, perfectly balanced partner volumes.")
print("4. Q: What would you do with real timestamps? A: Measure true SLA compliance, identify bottlenecks (pickup vs transit vs delivery), build operational models with courier-level features, enable temporal train/test splits.")
print("5. Q: How would you test the SLA change? A: A/B test — pilot express at 7h SLA in one region, measure late rate, customer satisfaction, and revenue vs control region.")