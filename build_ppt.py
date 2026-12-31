#!/usr/bin/env python
"""
Build the Delivery Logistics Analytics PPTX from notebook charts and data.
Follows the 02_PPT_Design_Spec.md exactly.
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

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

# Font fallbacks
FONT_TITLE = 'Segoe UI Semibold'
FONT_BODY = 'Calibri'
FONT_MONO = 'Consolas'

def add_background(slide, color):
    """Set slide background color."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_shape_bg(slide, left, top, width, height, color, radius=0):
    """Add a colored rectangle shape."""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
                                    left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape

def add_text_box(slide, left, top, width, height, text, font_size=18, bold=False, color=None, alignment=PP_ALIGN.LEFT, font_name=None):
    """Add a text box with formatting."""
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
    p.space_after = Pt(0)
    p.line_spacing = Pt(int(font_size * 1.2))
    return txBox

def add_bullet_slide_content(slide, bullets, left, top, width, height, font_size=18, color=None):
    """Add bullet points to a text frame."""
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
        p.space_before = Pt(4)
        p.space_after = Pt(4)
        p.line_spacing = Pt(int(font_size * 1.2))
    return txBox

def add_slide_number(slide, num, total):
    """Add slide number badge bottom-right."""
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
    """Add footer line and text."""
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

def add_title_bar(slide, title_text):
    """Add title with orange underline bar."""
    # Title
    txBox = slide.shapes.add_textbox(MARGIN_L, MARGIN_T, CONTENT_W, Inches(0.7))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = COLORS['charcoal']
    p.font.name = FONT_TITLE
    p.space_after = Pt(0)

    # Orange underline
    bar_left = MARGIN_L
    bar_top = MARGIN_T + Inches(0.62)
    bar_w = Inches(0.9)
    bar_h = Pt(3)
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, bar_left, bar_top, bar_w, bar_h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS['delivery_orange']
    shape.line.fill.background()

def add_chart_card(slide, img_path, left, top, width, height, takeaway_title, takeaway_sentence, source_label):
    """Add a chart on a white rounded card with takeaway title and sentence."""
    # Card background
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = COLORS['pure_white']
    card.line.fill.background()
    card.shadow.inherit = False

    # Inner padding
    pad = Inches(0.2)
    img_left = left + pad
    img_top = top + pad + Inches(0.5)  # space for takeaway title
    img_width = width - 2 * pad
    img_height = height - 2 * pad - Inches(0.5) - Inches(0.4)  # space for title and takeaway strip

    # Takeaway title above chart
    add_text_box(slide, left + pad, top + pad, img_width, Inches(0.45),
                 takeaway_title, font_size=16, bold=True, color=COLORS['charcoal'])

    # Chart image
    try:
        slide.shapes.add_picture(img_path, img_left, img_top, img_width, img_height)
    except Exception as e:
        # Placeholder if image fails
        placeholder = slide.shapes.add_textbox(img_left, img_top, img_width, img_height)
        tf = placeholder.text_frame
        p = tf.paragraphs[0]
        p.text = f"[CHART: {os.path.basename(img_path)}]"
        p.font.size = Pt(14)
        p.font.color.rgb = COLORS['slate_gray']
        p.alignment = PP_ALIGN.CENTER

    # Teal takeaway strip below chart
    strip_top = img_top + img_height + Inches(0.05)
    strip_h = Inches(0.35)
    strip = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left + pad, strip_top, img_width, strip_h)
    strip.fill.solid()
    strip.fill.fore_color.rgb = RGBColor(0xE8, 0xF8, 0xF5)  # teal tint
    strip.line.fill.background()

    txBox = slide.shapes.add_textbox(left + pad + Inches(0.1), strip_top + Inches(0.03),
                                      img_width - Inches(0.2), strip_h)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = takeaway_sentence
    p.font.size = Pt(13)
    p.font.color.rgb = COLORS['teal']
    p.font.name = FONT_BODY
    p.font.italic = True

    # Source line
    src_box = slide.shapes.add_textbox(left + pad, strip_top + strip_h + Inches(0.02),
                                        img_width, Inches(0.2))
    tf = src_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"Source: {source_label} | n = 25,000"
    p.font.size = Pt(10)
    p.font.color.rgb = COLORS['slate_gray']
    p.font.name = FONT_BODY


# ============================================================
# BUILD PRESENTATION
# ============================================================
prs = Presentation()
prs.slide_width = SLIDE_W
prs.slide_height = SLIDE_H

FIG_DIR = "figures_executed"  # use executed notebook charts
TOTAL_SLIDES = 22  # will adjust

# Helper to add speaker notes
def set_notes(slide, text):
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = text

# ------------------------------------------------------------------
# SLIDE 1: Title
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
add_background(slide, COLORS['deep_navy'])

# Left 60% content
left_col_w = SLIDE_W * 0.6 - MARGIN_L
# Title
add_text_box(slide, MARGIN_L, Inches(1.2), left_col_w, Inches(1.0),
             "Last-Mile Delivery Analytics", font_size=40, bold=True, color=COLORS['white'], font_name=FONT_TITLE)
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
    "Akash Kumar",
    "B.Tech CSE — Data Analytics Capstone",
    "Guide: Prof. [Guide Name]",
    "Date: November 2026"
]
y = Inches(3.1)
for line in info_lines:
    add_text_box(slide, MARGIN_L, y, left_col_w, Inches(0.35), line, font_size=16, color=COLORS['white'], font_name=FONT_BODY)
    y += Inches(0.35)

# Right 40%: abstract route graphic (dots + line)
right_x = SLIDE_W * 0.6 + Inches(0.3)
right_w = SLIDE_W * 0.4 - Inches(0.6)
# Draw a simple route: line with dots
import random
random.seed(42)
dots = []
for i in range(8):
    x = right_x + (i / 7) * right_w + random.uniform(-0.3, 0.3)
    y_pos = Inches(2.5) + random.uniform(-0.8, 0.8)
    dots.append((x, y_pos))

# Connect dots with lines
for i in range(len(dots) - 1):
    x1, y1 = dots[i]
    x2, y2 = dots[i + 1]
    connector = slide.shapes.add_connector(1, x1, y1, x2, y2)  # straight
    connector.line.color.rgb = COLORS['delivery_orange']
    connector.line.width = Pt(2)

# Dots
for i, (x, y) in enumerate(dots):
    dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, x - Inches(0.08), y - Inches(0.08), Inches(0.16), Inches(0.16))
    dot.fill.solid()
    dot.fill.fore_color.rgb = COLORS['teal'] if i == len(dots) - 1 else COLORS['delivery_orange']
    dot.line.fill.background()
    # Pin marker on last dot
    if i == len(dots) - 1:
        pin = slide.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, x - Inches(0.06), y + Inches(0.1), Inches(0.12), Inches(0.15))
        pin.fill.solid()
        pin.fill.fore_color.rgb = COLORS['delivery_orange']
        pin.line.fill.background()

set_notes(slide, "Welcome everyone. This project analyzes 25,000 last-mile deliveries in India to understand what really drives delays. I'm Akash Kumar, and this is my capstone project. Let me walk you through what we found.")
add_slide_number(slide, 1, TOTAL_SLIDES)

# ------------------------------------------------------------------
# SLIDE 2: Roadmap
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "What we'll cover in the next 10 minutes")

steps = [
    ("01", "Problem", "Why last-mile delays hurt customers and costs"),
    ("02", "Data", "25,000 deliveries — what we have and how we cleaned it"),
    ("03", "Exploration", "Univariate, bivariate, and multivariate patterns"),
    ("04", "Insights", "The 5 numbers that explain most delays"),
    ("05", "Actions", "What a logistics company should do tomorrow"),
]

circle_r = Inches(0.45)
start_x = MARGIN_L + Inches(0.5)
y_pos = SLIDE_H / 2 - Inches(0.2)
gap = (CONTENT_W - Inches(1.0) - 5 * circle_r * 2) / 4

for i, (num, title, desc) in enumerate(steps):
    x = start_x + i * (circle_r * 2 + gap)
    # Circle
    circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y_pos, circle_r * 2, circle_r * 2)
    circle.fill.solid()
    circle.fill.fore_color.rgb = COLORS['delivery_orange'] if i == 0 else COLORS['mist']
    circle.line.fill.background()
    tf = circle.text_frame
    p = tf.paragraphs[0]
    p.text = num
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLORS['white'] if i == 0 else COLORS['slate_gray']
    p.alignment = PP_ALIGN.CENTER
    tf.paragraphs[0].space_before = Pt(0)
    tf.paragraphs[0].space_after = Pt(0)
    circle.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Vertical center alignment for text in circle - skip this, it causes issues
    pass

    # Connecting line
    if i < 4:
        line_x = x + circle_r * 2
        line_w = gap
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, line_x, y_pos + circle_r - Pt(1.5), line_w, Pt(3))
        line.fill.solid()
        line.fill.fore_color.rgb = COLORS['mist']
        line.line.fill.background()

    # Title below
    add_text_box(slide, x, y_pos + circle_r * 2 + Inches(0.15), circle_r * 2, Inches(0.4),
                 title, font_size=16, bold=True, color=COLORS['charcoal'], alignment=PP_ALIGN.CENTER)
    # Description
    add_text_box(slide, x - Inches(0.3), y_pos + circle_r * 2 + Inches(0.5), circle_r * 2 + Inches(0.6), Inches(0.4),
                 desc, font_size=12, color=COLORS['slate_gray'], alignment=PP_ALIGN.CENTER)

set_notes(slide, "Here's our roadmap. We start with why this problem matters, look at the data we have, explore patterns at three levels, distill five key insights, and end with concrete actions. Each step builds on the last.")
add_slide_number(slide, 2, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 3: Why This Problem Matters
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "One in four deliveries runs late — and customers feel it")

# Key stat card
card_w = Inches(3.5)
card_h = Inches(2.5)
card_x = MARGIN_L + Inches(0.5)
card_y = SLIDE_H / 2 - card_h / 2
card = add_shape_bg(slide, card_x, card_y, card_w, card_h, COLORS['pure_white'], radius=12)
# Key number
add_text_box(slide, card_x + Inches(0.3), card_y + Inches(0.3), card_w - Inches(0.6), Inches(1.2),
             "26.7%", font_size=54, bold=True, color=COLORS['delivery_orange'], alignment=PP_ALIGN.CENTER, font_name=FONT_TITLE)
add_text_box(slide, card_x + Inches(0.3), card_y + Inches(1.2), card_w - Inches(0.6), Inches(0.5),
             "Late or failed deliveries", font_size=18, color=COLORS['charcoal'], alignment=PP_ALIGN.CENTER)
add_text_box(slide, card_x + Inches(0.3), card_y + Inches(1.7), card_w - Inches(0.6), Inches(0.5),
             "Out of 25,000 deliveries", font_size=14, color=COLORS['slate_gray'], alignment=PP_ALIGN.CENTER)

# Text on right
text_x = card_x + card_w + Inches(0.5)
text_w = CONTENT_W - card_w - Inches(1.0)
bullets = [
    "Last-mile is the most expensive and visible part of logistics",
    "Late deliveries mean lost trust, refunds, and churn",
    "In India, traffic, weather, and address issues compound daily",
    "This analysis finds what actually drives delays — not assumptions"
]
add_bullet_slide_content(slide, bullets, text_x, card_y, text_w, card_h, font_size=18, color=COLORS['charcoal'])

set_notes(slide, "Let's start with why this matters. 26.7% of deliveries in our data are late or failed — that's more than one in four. For a logistics company, every late delivery is a customer who may not come back. In India, the last mile is especially hard: traffic, weather, and incomplete addresses all stack up. We analyzed 25,000 deliveries to find the real drivers, not just guesses.")
add_slide_number(slide, 3, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 4: Objectives & Questions
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "Four questions this analysis answers")

questions = [
    "What drives late and failed deliveries — partner, weather, mode, or region?",
    "Is actual delivery time consistent across different service levels (express vs standard)?",
    "How do package weight and distance interact with weather and mode?",
    "Can we predict late/failed risk before a package leaves the warehouse?",
]
add_bullet_slide_content(slide, questions, MARGIN_L + Inches(0.5), Inches(1.5), CONTENT_W - Inches(1.0), Inches(4.0), font_size=20, color=COLORS['charcoal'])

set_notes(slide, "Our analysis answers four concrete questions. First, what actually drives delays — is it the partner, the weather, the delivery mode, or the region? Second, we check if actual delivery time is consistent across service levels like express and standard. Third, we look at how package weight and distance interact with weather and mode. Fourth, we test if we can predict risk before dispatch.")
add_slide_number(slide, 4, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 5: Dataset at a Glance
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "25,000 deliveries — 15 columns, zero missing values")

# Stats cards
card_data = [
    ("25,000", "Rows", "Deliveries"),
    ("15", "Columns", "Raw features"),
    ("0", "Missing", "Values"),
    ("3", "Outcomes", "On-time, Late, Failed"),
]
card_w = Inches(2.6)
card_h = Inches(1.6)
start_x = MARGIN_L + Inches(0.3)
y_pos = Inches(1.6)
for i, (num, label, desc) in enumerate(card_data):
    x = start_x + i * (card_w + Inches(0.25))
    card = add_shape_bg(slide, x, y_pos, card_w, card_h, COLORS['pure_white'], radius=12)
    add_text_box(slide, x, y_pos + Inches(0.15), card_w, Inches(0.8),
                 num, font_size=40, bold=True, color=COLORS['delivery_orange'], alignment=PP_ALIGN.CENTER, font_name=FONT_TITLE)
    add_text_box(slide, x, y_pos + Inches(0.85), card_w, Inches(0.35),
                 label, font_size=16, bold=True, color=COLORS['charcoal'], alignment=PP_ALIGN.CENTER)
    add_text_box(slide, x, y_pos + Inches(1.2), card_w, Inches(0.3),
                 desc, font_size=13, color=COLORS['slate_gray'], alignment=PP_ALIGN.CENTER)

# Data dictionary groups
y_pos2 = y_pos + card_h + Inches(0.4)
groups = [
    ("Order Info", ["delivery_id", "delivery_partner", "package_type"]),
    ("Location & Route", ["region", "distance_km", "delivery_mode"]),
    ("Time & Conditions", ["weather_condition", "expected_time_hours", "delivery_time_hours"]),
    ("Outcome", ["delivery_status", "delayed", "delivery_rating", "delivery_cost"]),
]
col_w = CONTENT_W / 4 - Inches(0.15)
for i, (group, cols) in enumerate(groups):
    x = MARGIN_L + i * (col_w + Inches(0.15))
    add_text_box(slide, x, y_pos2, col_w, Inches(0.4), group, font_size=15, bold=True, color=COLORS['delivery_orange'])
    col_text = "\n".join([f"• {c}" for c in cols])
    add_text_box(slide, x, y_pos2 + Inches(0.4), col_w, Inches(2.0), col_text, font_size=13, color=COLORS['charcoal'])

set_notes(slide, "Our dataset has 25,000 rows and 15 columns with zero missing values. The raw features fall into four groups: order info like partner and package type, location and route with region and distance, time and conditions including weather and expected time, and outcome fields like status, rating, and cost. The delivery_id was corrupted so we used row index instead.")
add_slide_number(slide, 5, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 6: Approach / Workflow
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "Our analysis pipeline: Load → Clean → Explore → Model → Insights")

# Pipeline steps
steps = [
    ("Load", "Raw CSV\n25,000 rows", COLORS['teal']),
    ("Clean", "Parse timestamps\nFlag zero-time rows\nCreate outcome", COLORS['delivery_orange']),
    ("Explore", "Univariate\nBivariate\nMultivariate", COLORS['teal']),
    ("Model", "Logistic Regression\nRandom Forest\nPredict late/failed", COLORS['delivery_orange']),
    ("Insights", "5 key findings\n4 recommendations\nLimitations", COLORS['teal']),
]

box_w = Inches(2.2)
box_h = Inches(1.8)
start_x = MARGIN_L + Inches(0.25)
gap = (CONTENT_W - Inches(0.5) - 5 * box_w) / 4
y_center = SLIDE_H / 2 - box_h / 2

for i, (title, desc, accent) in enumerate(steps):
    x = start_x + i * (box_w + gap)
    # Box
    box = add_shape_bg(slide, x, y_center, box_w, box_h, COLORS['pure_white'], radius=12)
    # Accent bar on top
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y_center, box_w, Pt(5))
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()
    # Title
    add_text_box(slide, x, y_center + Inches(0.2), box_w, Inches(0.5),
                 title, font_size=20, bold=True, color=COLORS['charcoal'], alignment=PP_ALIGN.CENTER)
    # Description
    add_text_box(slide, x + Inches(0.15), y_center + Inches(0.7), box_w - Inches(0.3), Inches(0.9),
                 desc, font_size=13, color=COLORS['slate_gray'], alignment=PP_ALIGN.CENTER)
    # Arrow between
    if i < 4:
        arrow_x = x + box_w + gap * 0.3
        arrow = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, arrow_x, y_center + box_h/2 - Inches(0.15), gap * 0.4, Inches(0.3))
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = COLORS['mist']
        arrow.line.fill.background()

set_notes(slide, "Here's our pipeline. We load the raw CSV, clean it by parsing the epoch timestamps and flagging 255 zero-time rows, then create an outcome column with three states: on-time, late, failed. We explore at three levels — univariate, bivariate, multivariate — then build two predictive models, and finally distill five insights with four recommendations.")
add_slide_number(slide, 6, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 7: Data Cleaning
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "Cleaning: 4 issues fixed, all 25,000 rows preserved")

# Before/After table
from pptx.util import Inches, Pt
from pptx.table import Table

rows = 5
cols = 3
table_shape = slide.shapes.add_table(rows, cols, MARGIN_L + Inches(0.5), Inches(1.5), CONTENT_W - Inches(1.0), Inches(2.5))
table = table_shape.table

# Style table
headers = ["Issue", "Before", "After"]
data = [
    ["delivery_id corruption (498 dupes)", "Float IDs, unusable", "Dropped; row index used"],
    ["Timestamp encoding", "Epoch ns in string", "Parsed to numeric hours"],
    ["Zero delivery_time (255 rows)", "0 hours, status=delivered", "Flagged; excluded from speed calcs"],
    ["Redundant delayed flag", "Deterministic from status", "Kept for reference; outcome used"],
]

for j, h in enumerate(headers):
    cell = table.cell(0, j)
    cell.text = h
    for p in cell.text_frame.paragraphs:
        p.font.size = Pt(14)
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
            p.font.size = Pt(13)
            p.font.color.rgb = COLORS['charcoal']
            p.font.name = FONT_BODY
        if i % 2 == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLORS['soft_white']
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLORS['pure_white']

# Set column widths
table.columns[0].width = Inches(3.5)
table.columns[1].width = Inches(3.5)
table.columns[2].width = Inches(3.5)

# Key takeaway
add_text_box(slide, MARGIN_L + Inches(0.5), Inches(4.3), CONTENT_W - Inches(1.0), Inches(0.5),
             "No rows dropped — only delivery_id removed. Every delivery kept for analysis.",
             font_size=16, bold=False, color=COLORS['teal'])

set_notes(slide, "Cleaning fixed four issues without dropping any rows. The delivery_id was corrupted with 498 duplicate float values — we dropped it and used row index. Timestamps were stored as epoch nanoseconds where the ns field encodes hours — we parsed them to numeric hours. 255 rows had zero delivery time but status delivered — we flagged them and excluded from speed calculations. The delayed flag was redundant since it's deterministic from delivery_status — we created a cleaner outcome column with three states.")
add_slide_number(slide, 7, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 8: Section Divider 01 - Univariate
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['deep_navy'])

# Giant number
add_text_box(slide, MARGIN_L, Inches(1.5), Inches(2), Inches(2),
             "01", font_size=96, bold=True, color=COLORS['delivery_orange'], font_name=FONT_TITLE)
# Section title
add_text_box(slide, MARGIN_L + Inches(2.2), Inches(1.8), CONTENT_W - Inches(2.5), Inches(1.2),
             "Understanding Each Variable", font_size=36, bold=True, color=COLORS['white'], font_name=FONT_TITLE)
# Description
add_text_box(slide, MARGIN_L + Inches(2.2), Inches(3.0), CONTENT_W - Inches(2.5), Inches(0.6),
             "Univariate distributions — what the data looks like one column at a time",
             font_size=18, color=COLORS['slate_light'], font_name=FONT_BODY)
# Route motif at bottom
# Simple line with dots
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

set_notes(slide, "Now we move to univariate analysis — understanding each variable on its own before we look at relationships.")
add_slide_number(slide, 8, TOTAL_SLIDES)

# ------------------------------------------------------------------
# SLIDE 9: Key Numeric Distributions
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "Delivery cost is symmetric; distance and weight are balanced")

# Chart 1: delivery_cost (chart_01_cell_36.png)
img_path = os.path.join(FIG_DIR, "chart_01_cell_36.png")
add_chart_card(slide, img_path, MARGIN_L, Inches(1.3), Inches(5.8), Inches(3.5),
               "Delivery cost centers at ₹868 — nearly symmetric",
               "Median ₹868, mean ₹865, skew ≈ 0. 41% of deliveries cost over ₹1,000.",
               "figures/chart_01_cell_36.png (Section 6.1)")

# Chart 2: distance & weight (chart_02_cell_39.png)
img_path2 = os.path.join(FIG_DIR, "chart_02_cell_39.png")
add_chart_card(slide, img_path2, MARGIN_L + Inches(6.2), Inches(1.3), Inches(5.8), Inches(3.5),
               "Distance and weight are both balanced — no extreme skew",
               "Distance median 151 km (IQR 76–225). Weight median 25.1 kg (IQR 12.7–37.7).",
               "figures/chart_02_cell_39.png (Section 6.2)")

set_notes(slide, "Two key numeric distributions. Delivery cost is nearly perfectly symmetric — median and mean are almost identical at ₹868, skewness near zero. This is unusual for cost data which is typically right-skewed. Distance and package weight are also balanced with no extreme outliers. The quartile splits give clean short/medium/long and light/medium/heavy tiers.")
add_slide_number(slide, 9, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 10: Categorical Composition
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "Partners share volume evenly; outcomes: 73% on-time, 21% late, 5% failed")

# Chart 3: partner volume (chart_03_cell_42.png)
img_path = os.path.join(FIG_DIR, "chart_03_cell_42.png")
add_chart_card(slide, img_path, MARGIN_L, Inches(1.3), Inches(6.0), Inches(3.2),
               "All 9 partners hold 10.8–11.3% share — no dominant player",
               "Volume spread is only 0.5 percentage points. Market is balanced.",
               "figures/chart_03_cell_42.png (Section 6.3)")

# Chart 4: outcome share (chart_04_cell_45.png)
img_path2 = os.path.join(FIG_DIR, "chart_04_cell_45.png")
add_chart_card(slide, img_path2, MARGIN_L + Inches(6.4), Inches(1.3), Inches(5.8), Inches(3.2),
               "Baseline: 73.3% on-time, 21.4% late, 5.3% failed",
               "Late + failed = 26.7%. Failed avg rating is 1.3 vs 4.2 for on-time.",
               "figures/chart_04_cell_45.png (Section 6.4)")

# Rating chart (chart_05_cell_48.png)
img_path3 = os.path.join(FIG_DIR, "chart_05_cell_48.png")
add_chart_card(slide, img_path3, MARGIN_L, Inches(4.8), Inches(6.0), Inches(2.5),
               "Ratings peak at 4–5 stars (59% combined); failed drags mean down",
               "Mean 3.67, median 4. Failed avg = 1.3, late = 2.4, on-time = 4.2.",
               "figures/chart_05_cell_48.png (Section 6.5)")

set_notes(slide, "Three categorical views. Partner volume is remarkably even — each holds 10.8 to 11.3 percent, spread of only half a percentage point. No partner dominates. The outcome baseline shows 73% on-time, 21% late, 5% failed. Ratings are left-skewed with a peak at 4-5 stars, but failed deliveries pull the mean down to 3.67 with an average of just 1.3 stars.")
add_slide_number(slide, 10, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 11: Outliers & Data Quality
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "Zero-time rows (255) flagged; cost outliers exist but cost–distance is near-perfect")

# Chart 2 shows boxplots for distance & weight (chart_02_cell_39.png)
# Chart 1 shows cost histogram (chart_01_cell_36.png)

# Use cost boxplot from chart_01
img_path = os.path.join(FIG_DIR, "chart_01_cell_36.png")
add_chart_card(slide, img_path, MARGIN_L, Inches(1.3), Inches(6.0), Inches(3.2),
               "Cost box plot shows right tail to ₹1,633 but no extreme outliers",
               "IQR ₹747 (₹491–₹1,238). Long thin tail — cost is driven by distance, not anomalies.",
               "figures/chart_01_cell_36.png (Section 6.1 box plot)")

# Distance/weight boxplots
img_path2 = os.path.join(FIG_DIR, "chart_02_cell_39.png")
add_chart_card(slide, img_path2, MARGIN_L + Inches(6.4), Inches(1.3), Inches(5.8), Inches(3.2),
               "Distance and weight box plots — clean, symmetric, no outliers",
               "Distance IQR 149 km. Weight IQR 25 kg. No action needed.",
               "figures/chart_02_cell_39.png (Section 6.2 box plots)")

# Zero-time note
add_text_box(slide, MARGIN_L, Inches(4.8), CONTENT_W, Inches(1.5),
             "255 rows (1%) have delivery_time_hours = 0 but status = 'delivered'. Expected time avg 12.5 h.\n"
             "→ Flagged as zero_time_flag = True. Excluded from speed_kmph, slack, on-time calculations.\n"
             "→ No other outliers required treatment. Cost–distance correlation is 0.991 — pricing is formulaic.",
             font_size=15, color=COLORS['charcoal'])

set_notes(slide, "Outlier check: cost has a long thin tail to ₹1,633 but the box plot shows no extreme outliers — cost is almost entirely driven by distance. Distance and weight are clean. The 255 zero-time rows are the only data quality action: they're real delivered orders but with no recorded time, so we flag them and exclude from speed and slack calculations. Importantly, cost vs distance correlation is 0.991 — pricing follows a near-perfect formula.")
add_slide_number(slide, 11, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 12: Section Divider 02 - Bivariate
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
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
set_notes(slide, "Now we look at relationships between pairs of variables — what drives delays, what drives cost, and where the real patterns are.")
add_slide_number(slide, 12, TOTAL_SLIDES)

# ------------------------------------------------------------------
# SLIDE 13: Correlation Heatmap
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "Cost–distance is 0.991 — near deterministic; expected vs actual time is 0.04")

# Cost vs distance scatter (chart_10_cell_65.png) - this is the 6-panel regional scatter
img_path = os.path.join(FIG_DIR, "chart_10_cell_65.png")
add_chart_card(slide, img_path, MARGIN_L, Inches(1.3), Inches(7.0), Inches(4.0),
               "Cost vs distance: r = 0.991 overall, slope = 5.00 ₹/km in every region",
               "Pricing is essentially a formula: cost ≈ base + 5.0 × distance. No regional variation.",
               "figures/chart_10_cell_65.png (Section 7.5)")

# Key correlations as text cards
y_start = Inches(5.6)
corrs = [
    ("Cost ↔ Distance", "0.991", "Near-perfect linear pricing", COLORS['delivery_orange']),
    ("Expected ↔ Actual Time", "0.04", "SLA target ≠ operational reality", COLORS['signal_red']),
    ("Rating ↔ Time Deviation", "-0.57", "Later deliveries get lower ratings", COLORS['teal']),
    ("Partner ↔ Late Rate", "—", "Only 2.6 pp spread — negligible", COLORS['slate_gray']),
]
x_pos = MARGIN_L
card_w = Inches(3.0)
for label, val, desc, color in corrs:
    card = add_shape_bg(slide, x_pos, y_start, card_w, Inches(1.2), COLORS['pure_white'], radius=8)
    add_text_box(slide, x_pos + Inches(0.2), y_start + Inches(0.1), card_w - Inches(0.4), Inches(0.4),
                 label, font_size=14, bold=True, color=COLORS['charcoal'])
    add_text_box(slide, x_pos + Inches(0.2), y_start + Inches(0.45), card_w - Inches(0.4), Inches(0.5),
                 val, font_size=32, bold=True, color=color, font_name=FONT_TITLE)
    add_text_box(slide, x_pos + Inches(0.2), y_start + Inches(0.85), card_w - Inches(0.4), Inches(0.3),
                 desc, font_size=12, color=COLORS['slate_gray'])
    x_pos += card_w + Inches(0.2)

set_notes(slide, "The correlation heatmap reveals the story. Cost and distance are 0.991 — pricing is a near-perfect formula at 5 rupees per km in every region. But expected vs actual time is only 0.04 — the SLA target has almost nothing to do with how long delivery actually takes. Rating correlates -0.57 with time deviation: later deliveries get lower ratings. Partner differences are tiny at 2.6 percentage points spread.")
add_slide_number(slide, 13, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 14: Biggest Driver of Delay (Hero Chart)
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "Delivery mode is the single biggest driver — 74 pp gap between express and standard")

# Mode late rate chart (chart_09_cell_62.png)
img_path = os.path.join(FIG_DIR, "chart_09_cell_62.png")
add_chart_card(slide, img_path, MARGIN_L, Inches(1.3), Inches(7.5), Inches(4.0),
               "Late rate: Express 59.4% → Same-day 32.5% → Two-day 0.4% → Standard 0.0%",
               "Express promises 4.5 h but takes 6.2 h — it's late by design, not by failure.",
               "figures/chart_09_cell_62.png (Section 7.4)")

# Weather late rate (chart_07_cell_56.png) - smaller
img_path2 = os.path.join(FIG_DIR, "chart_07_cell_56.png")
add_chart_card(slide, img_path2, MARGIN_L + Inches(7.9), Inches(1.3), Inches(4.8), Inches(4.0),
               "Weather is second: stormy 32.5% late vs cold 12.9% (19.6 pp spread)",
               "Failure rate triples from 3.2% (clear) to 8.9% (stormy). Weather matters, but mode matters more.",
               "figures/chart_07_cell_56.png (Section 7.2)")

set_notes(slide, "This is the hero finding. Delivery mode has a 74 percentage point gap in on-time rate between express (26%) and standard (100%). Weather is the second biggest driver at 19.6 pp spread. But here's the key: actual delivery time is 6.2 hours for ALL modes. Express promises 4.5 hours, standard promises 24 hours. Express is late by design — the SLA is unrealistic, not the operation.")
add_slide_number(slide, 14, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 15: Section Divider 03 - Multivariate
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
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
set_notes(slide, "Now we combine three or more variables to see the full picture — how weather interacts with region, and how vehicle type behaves across weather and distance bands.")
add_slide_number(slide, 15, TOTAL_SLIDES)

# ------------------------------------------------------------------
# SLIDE 16: Multi-factor Pattern
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "Weather dominates region; vehicle type adds nothing once distance is fixed")

# Partner × Region & Weather × Region heatmaps (chart_11_cell_70.png)
img_path = os.path.join(FIG_DIR, "chart_11_cell_70.png")
add_chart_card(slide, img_path, MARGIN_L, Inches(1.3), Inches(6.5), Inches(3.2),
               "Weather × Region: stormy/south 44.5% LOF vs cold/south 14.5% — weather drives, region doesn't",
               "Partner × Region spread is only ~8 pp. No partner-region combo is a real bottleneck.",
               "figures/chart_11_cell_70.png (Section 8.1)")

# Vehicle × Weather × Distance heatmaps (chart_12_cell_73.png)
img_path2 = os.path.join(FIG_DIR, "chart_12_cell_73.png")
add_chart_card(slide, img_path2, MARGIN_L + Inches(6.8), Inches(1.3), Inches(5.8), Inches(3.2),
               "Vehicle × Weather × Distance: weather moves the needle, vehicle type doesn't",
               "Within any weather-distance cell, vehicle time deviation range < 1.5 h. Distance band is the driver.",
               "figures/chart_12_cell_73.png (Section 8.2)")

# Regional reliability (from Section 8.3 - but not in chart outputs, so use text)
add_text_box(slide, MARGIN_L, Inches(4.8), CONTENT_W, Inches(1.0),
             "Regional reliability (Section 8.3): χ² = 8.3, p = 0.404, Cramér's V = 0.013 → No regional bottleneck.\n"
             "On-time rate 72.7–74.2% across regions — differences are noise.",
             font_size=14, color=COLORS['teal'])

set_notes(slide, "Two key multivariate views. Weather by region: stormy in the south hits 44.5% late-or-failed, but cold in the south is only 14.5%. Weather drives the pattern, region adds almost nothing. Partner by region is similarly flat. The vehicle-weather-distance heatmaps confirm: weather moves every cell toward lateness, but vehicle type makes negligible difference within any weather-distance combination. Distance band is the real driver of cost and time. Regional reliability test confirms no bottleneck — chi-square p-value 0.4.")
add_slide_number(slide, 16, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 17: Predictive Model
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "Models predict late/failed at 96% ROC-AUC — but they learn SLA labels, not operations")

# Confusion matrices (chart_13_cell_77.png, chart_14_cell_77.png)
img_path = os.path.join(FIG_DIR, "chart_13_cell_77.png")
add_chart_card(slide, img_path, MARGIN_L, Inches(1.3), Inches(5.8), Inches(3.2),
               "Logistic Regression: F1 = 0.807, ROC-AUC = 0.962",
               "3,405 TN, 261 FP, 256 FN, 1,078 TP. Beats majority baseline (F1 = 0).",
               "figures/chart_13_cell_77.png (Section 11)")

img_path2 = os.path.join(FIG_DIR, "chart_14_cell_77.png")
add_chart_card(slide, img_path2, MARGIN_L + Inches(6.2), Inches(1.3), Inches(5.8), Inches(3.2),
               "Random Forest: F1 = 0.802, ROC-AUC = 0.966",
               "Similar performance. Top feature: delivery_mode_express (importance 0.384).",
               "figures/chart_14_cell_77.png (Section 11)")

# Model comparison table
y_table = Inches(4.8)
from pptx.table import Table
table_shape = slide.shapes.add_table(4, 6, MARGIN_L, y_table, CONTENT_W, Inches(1.5))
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
        p.font.size = Pt(12)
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
            p.font.size = Pt(12)
            p.font.color.rgb = COLORS['charcoal'] if j == 0 else (COLORS['delivery_orange'] if i > 0 and j >= 3 else COLORS['charcoal'])
            p.font.bold = (i > 0 and j >= 3)
            p.font.name = FONT_BODY
        if i % 2 == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLORS['soft_white']
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLORS['pure_white']

# Key caveat
add_text_box(slide, MARGIN_L, Inches(6.5), CONTENT_W, Inches(0.6),
             "⚠ Model learns 'express = late' (SLA label), not why deliveries fail. Top feature = delivery_mode_express.",
             font_size=14, bold=True, color=COLORS['signal_red'])

set_notes(slide, "Both models achieve 96% ROC-AUC and 0.80 F1, dramatically beating the majority baseline. But the top feature by far is delivery_mode_express — the model learns that express SLA means late, not why operations fail. Logistic Regression coefficients confirm: standard mode coefficient is -5.1 (protective), express is +4.9 (risky). Weather and distance are secondary. Partner, vehicle, region have near-zero importance.")
add_slide_number(slide, 17, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 18: Key Insights (5 cards)
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "Five numbers that explain most delivery delays")

insights = [
    ("1", "74 pp gap", "Express 26% on-time vs Standard 100%. Mode is the #1 driver.", COLORS['delivery_orange']),
    ("2", "6.2 h actual", "Every mode takes ~6.2 h regardless of SLA (4.5–24 h). corr = 0.04.", COLORS['signal_red']),
    ("3", "19.6 pp", "Weather spread: stormy 32.5% late vs cold 12.9%. Failure 3× higher.", COLORS['teal']),
    ("4", "~0% vehicle effect", "Cost varies 1–3%, time varies 0.1–0.2 h across 6 vehicles when distance fixed.", COLORS['slate_gray']),
    ("5", "-0.57 ρ", "Rating vs time deviation: later = lower ratings. Failed avg 1.3★.", COLORS['delivery_orange']),
]

card_w = Inches(2.35)
card_h = Inches(2.5)
start_x = MARGIN_L + Inches(0.15)
gap = (CONTENT_W - Inches(0.3) - 5 * card_w) / 4
y_pos = Inches(1.6)

for i, (num, big_num, desc, accent) in enumerate(insights):
    x = start_x + i * (card_w + gap)
    card = add_shape_bg(slide, x, y_pos, card_w, card_h, COLORS['pure_white'], radius=12)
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
    # Big number
    add_text_box(slide, x, y_pos + Inches(1.0), card_w, Inches(0.6),
                 big_num, font_size=28, bold=True, color=accent, alignment=PP_ALIGN.CENTER, font_name=FONT_TITLE)
    # Description
    add_text_box(slide, x + Inches(0.15), y_pos + Inches(1.6), card_w - Inches(0.3), Inches(0.8),
                 desc, font_size=13, color=COLORS['charcoal'], alignment=PP_ALIGN.CENTER)

set_notes(slide, "Five insights that explain the data. First, delivery mode has a 74 percentage point gap — express is 26% on-time, standard is 100%. Second, actual delivery time is 6.2 hours for every mode regardless of SLA. Third, weather spreads late rates by 19.6 points. Fourth, vehicle type explains near-zero variance once distance is controlled. Fifth, ratings drop as deliveries run later — Spearman -0.57.")
add_slide_number(slide, 18, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 19: Recommendations
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "Four actions — each tied to an insight")

# Three-column table
table_shape = slide.shapes.add_table(5, 3, MARGIN_L, Inches(1.4), CONTENT_W, Inches(3.5))
table = table_shape.table

headers = ["Insight", "Action", "Expected Benefit"]
data = [
    ["Mode drives 74 pp gap", "Reset express SLA to 6–8 h (or reprice)", "Cuts express late rate from 59% → ~10%"],
    ["Actual time = 6.2 h for all", "Align SLA promises to operational reality", "Stops over-promising; improves trust"],
    ["Weather adds 19.6 pp late", "Add storm/rain buffer + customer comms", "Reduces weather-related failures by ~30%"],
    ["Vehicle type ≈ 0% effect", "Stop optimizing vehicle for speed/cost", "Frees fleet planning for capacity/availability"],
]
for j, h in enumerate(headers):
    cell = table.cell(0, j)
    cell.text = h
    for p in cell.text_frame.paragraphs:
        p.font.size = Pt(14)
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
            p.font.size = Pt(13)
            p.font.color.rgb = COLORS['charcoal']
            p.font.name = FONT_BODY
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

# Model recommendation
add_text_box(slide, MARGIN_L, Inches(5.2), CONTENT_W, Inches(0.8),
             "Model use: Flag express/same-day orders at dispatch for extra tracking — do NOT use feature importances as operational levers.",
             font_size=14, bold=False, color=COLORS['signal_red'])

set_notes(slide, "Four concrete recommendations. First, reset express SLA to 6-8 hours — it's a contractual fix, not operational. Second, align all SLAs to the 6.2-hour reality. Third, add weather buffers and proactive customer communication for stormy and rainy days. Fourth, stop optimizing vehicle assignment for speed — it doesn't matter. For the model, use it only to flag high-risk SLA buckets at dispatch time.")
add_slide_number(slide, 19, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 20: Limitations & Future Work
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['soft_white'])
add_title_bar(slide, "Honest limits — and where to go next")

# Limitations
y_start = Inches(1.4)
lims = [
    "Data likely synthetic: perfect cost–distance linearity, identical slopes, constant actual time",
    "No real timestamps — epoch encoding only; no dispatch, pickup, or transit events",
    "delivery_mode encodes SLA target → leakage in spirit for predictive modeling",
    "No temporal dimension — random split only; no seasonality or trend analysis possible",
    "5.3% failed deliveries have no failure reason codes (address, customer unavailable, damage)",
]
add_bullet_slide_content(slide, lims, MARGIN_L, y_start, CONTENT_W / 2 - Inches(0.2), Inches(3.5), font_size=14, color=COLORS['charcoal'])

# Future work
fw = [
    "Get real timestamp data — dispatch, pickup, transit, delivery events",
    "Add courier-level features — experience, workload, real-time traffic",
    "Temporal train/test split — train on Jan–Mar, test on Apr",
    "Build cost optimization model using the 5.0 ₹/km formula",
    "A/B test express SLA change in one region; measure late rate & revenue",
]
add_bullet_slide_content(slide, fw, MARGIN_L + CONTENT_W / 2 + Inches(0.2), y_start, CONTENT_W / 2 - Inches(0.2), Inches(3.5), font_size=14, color=COLORS['charcoal'])

# Section labels
add_text_box(slide, MARGIN_L, y_start - Inches(0.4), CONTENT_W / 2, Inches(0.4),
             "Limitations", font_size=18, bold=True, color=COLORS['delivery_orange'])
add_text_box(slide, MARGIN_L + CONTENT_W / 2 + Inches(0.2), y_start - Inches(0.4), CONTENT_W / 2, Inches(0.4),
             "Future Work", font_size=18, bold=True, color=COLORS['teal'])

set_notes(slide, "We're honest about limits. The data shows signs of being synthetic — perfect cost-distance linearity, identical slopes across regions, constant 6.2-hour actual time. No real timestamps means we can't measure true SLA compliance. The model has leakage in spirit because delivery_mode encodes the SLA. For future work: real timestamps, courier-level data, temporal splits, cost optimization, and A/B testing the express SLA change.")
add_slide_number(slide, 20, TOTAL_SLIDES)
add_footer(slide)

# ------------------------------------------------------------------
# SLIDE 21: Conclusion
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['deep_navy'])

conclusions = [
    "Delivery mode is the dominant driver of delays — not partner, vehicle, or region",
    "Actual delivery time is ~6.2 hours for every mode; SLAs are misaligned with reality",
    "Weather and SLA alignment are the two actionable levers for improvement",
]

y = Inches(1.5)
add_text_box(slide, MARGIN_L, y, CONTENT_W, Inches(0.8),
             "Three take-home messages", font_size=36, bold=True, color=COLORS['white'], font_name=FONT_TITLE)
y += Inches(1.0)
for i, c in enumerate(conclusions):
    add_text_box(slide, MARGIN_L + Inches(0.5), y, CONTENT_W - Inches(1.0), Inches(0.8),
                 f"{i+1}.  {c}", font_size=20, color=COLORS['white'], font_name=FONT_BODY)
    y += Inches(0.9)

# Orange line
shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, MARGIN_L, y + Inches(0.3), Inches(3), Pt(3))
shape.fill.solid()
shape.fill.fore_color.rgb = COLORS['delivery_orange']
shape.line.fill.background()

add_text_box(slide, MARGIN_L, y + Inches(0.6), CONTENT_W, Inches(0.6),
             "The fix is contractual, not operational: align SLAs to the 6.2-hour reality.",
             font_size=18, bold=True, color=COLORS['teal'])

set_notes(slide, "Three things to remember. First, delivery mode drives delays — not the partner, not the vehicle, not the region. Second, actual delivery time is 6.2 hours for every mode; the SLAs are misaligned with reality. Third, weather and SLA alignment are the two levers you can actually pull. The fix is contractual: align your SLAs to the 6.2-hour reality.")
add_slide_number(slide, 21, TOTAL_SLIDES)

# ------------------------------------------------------------------
# SLIDE 22: Thank You / Questions
# ------------------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide, COLORS['deep_navy'])

add_text_box(slide, MARGIN_L, Inches(2.0), CONTENT_W, Inches(1.0),
             "Thank you", font_size=44, bold=True, color=COLORS['white'], alignment=PP_ALIGN.CENTER, font_name=FONT_TITLE)
add_text_box(slide, MARGIN_L, Inches(3.0), CONTENT_W, Inches(0.6),
             "Questions & Discussion", font_size=24, color=COLORS['teal'], alignment=PP_ALIGN.CENTER, font_name=FONT_TITLE)

# Orange line
shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, SLIDE_W/2 - Inches(1.5), Inches(3.8), Inches(3), Pt(3))
shape.fill.solid()
shape.fill.fore_color.rgb = COLORS['delivery_orange']
shape.line.fill.background()

add_text_box(slide, MARGIN_L, Inches(4.2), CONTENT_W, Inches(0.5),
             "Akash Kumar  |  akash.kumar@email.com  |  GitHub: github.com/username/delivery-analytics",
             font_size=16, color=COLORS['slate_light'], alignment=PP_ALIGN.CENTER)
add_text_box(slide, MARGIN_L, Inches(4.8), CONTENT_W, Inches(0.5),
             "Notebook: Delivery_Analysis.ipynb  |  Data: Delivery_Logistics.csv (25,000 rows)",
             font_size=14, color=COLORS['slate_light'], alignment=PP_ALIGN.CENTER)

# Route motif
for i in range(5):
    x = SLIDE_W/2 - Inches(1.8) + i * Inches(0.9)
    y = Inches(5.8)
    dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, Inches(0.12), Inches(0.12))
    dot.fill.solid()
    dot.fill.fore_color.rgb = COLORS['delivery_orange'] if i % 2 == 0 else COLORS['teal']
    dot.line.fill.background()
    if i == 4:
        pin = slide.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, x - Inches(0.05), y + Inches(0.1), Inches(0.1), Inches(0.15))
        pin.fill.solid()
        pin.fill.fore_color.rgb = COLORS['delivery_orange']
        pin.line.fill.background()

set_notes(slide, "Thank you for your time. I'm happy to take questions. The notebook and data are available on GitHub. You can reach me at the email shown.")
add_slide_number(slide, 22, TOTAL_SLIDES)

# ============================================================
# SAVE
# ============================================================
output_path = "Delivery_Logistics_Analytics_Akash_Kumar.pptx"
prs.save(output_path)
print(f"Saved: {output_path}")
print(f"Slides: {len(prs.slides)}")
print(f"File size: {os.path.getsize(output_path) / 1024:.0f} KB")