from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.enums import TA_LEFT, TA_CENTER

output_path = r"d:\Ai Ads Claude\ai-ads-claude\reports\chat-session-2026-04-29.pdf"

doc = SimpleDocTemplate(
    output_path,
    pagesize=A4,
    rightMargin=0.75*inch,
    leftMargin=0.75*inch,
    topMargin=0.75*inch,
    bottomMargin=0.75*inch,
)

W = A4[0] - 1.5*inch

styles = getSampleStyleSheet()

BRAND = colors.HexColor("#1E3A5F")
ACCENT = colors.HexColor("#2563EB")
LIGHT = colors.HexColor("#F3F4F6")
MUTED = colors.HexColor("#6B7280")
WHITE = colors.white

title_style = ParagraphStyle("title", parent=styles["Title"],
    fontSize=22, textColor=WHITE, alignment=TA_CENTER, spaceAfter=4,
    fontName="Helvetica-Bold")

subtitle_style = ParagraphStyle("subtitle", parent=styles["Normal"],
    fontSize=10, textColor=colors.HexColor("#CBD5E1"), alignment=TA_CENTER,
    spaceAfter=0, fontName="Helvetica")

h1 = ParagraphStyle("h1", parent=styles["Heading1"],
    fontSize=14, textColor=WHITE, fontName="Helvetica-Bold",
    spaceAfter=6, spaceBefore=0, leading=18)

h2 = ParagraphStyle("h2", parent=styles["Heading2"],
    fontSize=11, textColor=ACCENT, fontName="Helvetica-Bold",
    spaceAfter=4, spaceBefore=8, leading=14)

body = ParagraphStyle("body", parent=styles["Normal"],
    fontSize=9, textColor=colors.HexColor("#374151"), fontName="Helvetica",
    spaceAfter=4, leading=13)

bullet = ParagraphStyle("bullet", parent=body,
    leftIndent=14, bulletIndent=4, spaceAfter=2)

label = ParagraphStyle("label", parent=body,
    fontSize=8, textColor=MUTED, fontName="Helvetica-Oblique")

code = ParagraphStyle("code", parent=body,
    fontName="Courier", fontSize=8, textColor=colors.HexColor("#1F2937"),
    backColor=colors.HexColor("#F9FAFB"), leftIndent=8, spaceAfter=4, leading=12)

story = []


def section_banner(number, title):
    data = [[Paragraph(f"{number}. {title}", h1)]]
    t = Table(data, colWidths=[W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BRAND),
        ("ROWPADDING", (0, 0), (-1, -1), 8),
        ("BOX", (0, 0), (-1, -1), 0, BRAND),
    ]))
    return t


def option_box(letter, heading, bullets):
    rows = [
        [Paragraph(f"Option {letter} — {heading}", ParagraphStyle("ob",
            parent=body, fontName="Helvetica-Bold", fontSize=9, textColor=BRAND))],
    ]
    for b in bullets:
        rows.append([Paragraph(f"• {b}", bullet)])
    t = Table(rows, colWidths=[W - 24])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#EFF6FF")),
        ("BACKGROUND", (0, 1), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#BFDBFE")),
        ("ROWPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
    ]))
    return t


# Header banner
header_data = [[
    Paragraph("AI Ads Claude — Chat Session", title_style),
    Paragraph("2026-04-29 | Skill Exploration &amp; Intake | sandeepp@4xdigital.ai", subtitle_style),
]]
header_tbl = Table(header_data, colWidths=[W])
header_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), BRAND),
    ("ROWPADDING", (0, 0), (-1, -1), 14),
    ("BOX", (0, 0), (-1, -1), 0, BRAND),
]))
story.append(header_tbl)
story.append(Spacer(1, 0.2 * inch))

# 1. AUDIT
story.append(section_banner("1", "/ads-audit — Ad Performance Auditor"))
story.append(Spacer(1, 0.1 * inch))
story.append(Paragraph("Ready to diagnose your campaigns. Provide data in any of these formats:", body))
story.append(Spacer(1, 6))
story.append(option_box("A", "Manual Input", [
    "Platform (Meta, Google, TikTok, LinkedIn, etc.)",
    "Campaign objective (awareness, traffic, conversions, leads)",
    "Date range / how long running",
    "Spend, Impressions, Clicks, CTR, CPC",
    "Conversions, Conversion Rate, CPA or ROAS",
    "Frequency (if available) · Ad creative type",
]))
story.append(Spacer(1, 6))
story.append(option_box("B", "Screenshot", [
    "Share an Ads Manager screenshot — I’ll extract all metrics",
    "I’ll ask follow-up questions for any critical missing data",
]))
story.append(Spacer(1, 6))
story.append(option_box("C", "Described Data", [
    "Plain-language description works too",
    "e.g. “I’m spending $50/day on Meta, getting clicks but no purchases”",
]))
story.append(Spacer(1, 6))
story.append(Paragraph("Also helpful: industry/business type · primary goal (lower CPA, higher ROAS, more volume) · any specific issues noticed.", label))
story.append(Spacer(1, 0.15 * inch))

# 2. BUDGET
story.append(section_banner("2", "/ads-budget — Budget Allocation & ROI Projector"))
story.append(Spacer(1, 0.1 * inch))
story.append(Paragraph("Provide these inputs and I’ll produce three budget scenarios with full ROI projections:", body))
story.append(Spacer(1, 6))
inputs = [
    ["#", "Input", "Example / Note"],
    ["1", "Monthly Budget (required)", "$1,000 / $3K / $5,000/mo"],
    ["2", "Business Type", "E-commerce · SaaS · Local Service · Agency · Creator · Restaurant"],
    ["3", "Average Order Value (AOV)", "$97 course · $500 service package · $65 avg cart"],
    ["4", "Customer Lifetime Value (LTV)", "AOV × 2.5 if unknown"],
    ["5", "Profit Margin", "% of revenue after COGS — sets your break-even CPA"],
]
inp_tbl = Table(inputs, colWidths=[0.3 * inch, 1.8 * inch, W - 2.1 * inch - 0.3 * inch])
inp_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
    ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 8),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT]),
    ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#E5E7EB")),
    ("ROWPADDING", (0, 0), (-1, -1), 5),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
]))
story.append(inp_tbl)
story.append(Spacer(1, 6))
story.append(Paragraph("Optional: platforms of interest · existing pixel data · platforms to exclude.", label))
story.append(Spacer(1, 0.15 * inch))

# 3. LANDING
story.append(section_banner("3", "/ads-landing — Landing Page Audit & Optimizer"))
story.append(Spacer(1, 0.1 * inch))
story.append(Paragraph("Two modes available:", body))
story.append(Spacer(1, 6))
story.append(option_box("A", "Audit an Existing Page — provide a URL", [
    "Overall score (0-100) across 8 weighted categories",
    "Message match · CTA clarity · Trust signals · Above-the-fold impact",
    "Copy quality · Form friction · Mobile optimization · Page speed",
    "Section-by-section before/after copy rewrites",
    "Priority action plan ranked by conversion impact",
]))
story.append(Spacer(1, 6))
story.append(option_box("B", "Build from Scratch — answer 5 questions", [
    "Business type — what do you sell?",
    "Primary offer — purchase, free trial, book a call, download?",
    "Target audience — who is this page for and what is their main pain point?",
    "Conversion action — buy, sign up, call, book, download?",
    "Price point — free, paid, subscription?",
]))
story.append(Spacer(1, 0.15 * inch))

# 4. COMPETITORS
story.append(section_banner("4", "/ads-competitors — Competitive Ad Intelligence"))
story.append(Spacer(1, 0.1 * inch))
story.append(Paragraph("Requires your business URL. From a single URL I will:", body))
story.append(Spacer(1, 6))
steps = [
    "Fetch your site to map positioning, offer, and audience",
    "Search for 3-5 direct and indirect competitors",
    "Fetch each competitor’s website",
    "Scan Meta Ad Library, Google Ads Transparency Center, and LinkedIn for active ads",
    "Reverse-engineer targeting, creative approach, and messaging",
    "Identify gaps — what competitors are NOT doing that you can own",
    "Build your “Beat the Competition” strategy with specific ad angles and hooks",
    "Deliver everything as ADS-COMPETITORS.md",
]
for s in steps:
    story.append(Paragraph(f"• {s}", bullet))
story.append(Spacer(1, 6))
story.append(Paragraph("Optional: industry/niche · known competitors to include · primary platform focus.", label))
story.append(Spacer(1, 0.15 * inch))

# 5. CREATIVE
story.append(section_banner("5", "/ads-creative — Creative Brief Generator"))
story.append(Spacer(1, 0.1 * inch))
story.append(Paragraph("Generates 5 production-ready briefs for designers, video editors, and UGC creators.", body))
story.append(Spacer(1, 6))
briefs = [
    ["Brief", "Format", "Deliverables"],
    ["1", "Static Image Ad", "3 concept variations × 3 sizes (1:1, 4:5, 9:16)"],
    ["2", "Carousel Ad", "5-slide primary + 3-slide alternate · 1:1 format"],
    ["3", "Short Video (15s)", "2 concept variations · 9:16 + 1:1 · full shot list"],
    ["4", "Long Video (60s)", "1 concept · 9:16 + 16:9 · full script + B-roll list"],
    ["5", "UGC-Style Ad", "3 concept variations · 9:16 · talking points + authenticity notes"],
]
br_tbl = Table(briefs, colWidths=[0.4 * inch, 1.7 * inch, W - 2.1 * inch - 0.4 * inch])
br_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
    ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 8),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT]),
    ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#E5E7EB")),
    ("ROWPADDING", (0, 0), (-1, -1), 5),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
]))
story.append(br_tbl)
story.append(Spacer(1, 6))
story.append(Paragraph("Required inputs: product/service description · target audience · top 3 selling points · brand colors · target platforms.", label))
story.append(Spacer(1, 0.15 * inch))

# 6. QUICK
story.append(section_banner("6", "/ads-quick — 60-Second Ad Readiness Snapshot"))
story.append(Spacer(1, 0.1 * inch))
story.append(Paragraph("Single-pass homepage analysis. No subagents. Output under 40 lines. Requires a URL.", body))
story.append(Spacer(1, 6))
scores = [
    ["Dimension", "Weight", "What It Measures"],
    ["Value Proposition", "20 pts", "Is it clear what you sell and why it matters?"],
    ["Offer Clarity", "20 pts", "Is there a specific offer with a clear next step?"],
    ["CTA Quality", "20 pts", "Strong, specific CTA visible above the fold?"],
    ["Landing Page Readiness", "20 pts", "Fast, mobile-friendly, conversion-optimised layout?"],
    ["Trust Signals", "20 pts", "Reviews, testimonials, logos, certifications present?"],
]
sc_tbl = Table(scores, colWidths=[1.8 * inch, 0.7 * inch, W - 2.5 * inch - 0.5 * inch])
sc_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
    ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 8),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT]),
    ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#E5E7EB")),
    ("ROWPADDING", (0, 0), (-1, -1), 5),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("ALIGN", (1, 0), (1, -1), "CENTER"),
]))
story.append(sc_tbl)
story.append(Spacer(1, 6))
story.append(Paragraph("/ads quick yourwebsite.com   ->   score + platform + budget + one next step", code))
story.append(Spacer(1, 0.15 * inch))

# Skills Reference
story.append(HRFlowable(width=W, thickness=0.5, color=colors.HexColor("#E5E7EB")))
story.append(Spacer(1, 8))
story.append(Paragraph("Complete Skills Reference", h2))

ref = [
    ["Command", "Purpose"],
    ["/ads audit", "Analyze existing campaigns — CTR, CPA, ROAS vs benchmarks, creative fatigue, budget waste"],
    ["/ads budget <amount>", "Allocate monthly budget across platforms with 3 scenarios and ROI projections"],
    ["/ads landing <url>", "Score a landing page 0-100 and get before/after copy rewrites"],
    ["/ads competitors <url>", "Identify 3-5 competitors, reverse-engineer their ads, find positioning gaps"],
    ["/ads creative <url>", "Generate 5 creative briefs: static, carousel, 15s video, 60s video, UGC"],
    ["/ads quick <url>", "60-second ad readiness snapshot — score + platform recommendation"],
    ["/ads strategy <url>", "Full 5-agent parallel strategy: audience + creative + funnel + budget + competitors"],
    ["/ads audience <url>", "Build 5-7 detailed audience personas with platform targeting parameters"],
    ["/ads copy <platform>", "Generate 10+ ad copy variations with A/B testing and character-count compliance"],
    ["/ads hooks <url>", "Generate 20+ scroll-stopping hooks by psychological angle"],
    ["/ads video <url>", "Write video scripts for 15s, 30s, and 60s with shot-by-shot breakdowns"],
    ["/ads funnel <url>", "Build a full TOFU/MOFU/BOFU/retargeting funnel architecture"],
    ["/ads keywords <url>", "Build a complete Google Ads keyword strategy with ad group structure"],
    ["/ads testing <url>", "Create an A/B testing plan with 90-day calendar"],
    ["/ads report-pdf", "Convert a markdown strategy report into a PDF"],
]
ref_tbl = Table(ref, colWidths=[1.8 * inch, W - 1.8 * inch])
ref_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), BRAND),
    ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 8),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT]),
    ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#E5E7EB")),
    ("ROWPADDING", (0, 0), (-1, -1), 5),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("FONTNAME", (0, 1), (0, -1), "Courier"),
    ("TEXTCOLOR", (0, 1), (0, -1), ACCENT),
]))
story.append(ref_tbl)
story.append(Spacer(1, 0.2 * inch))

# Footer
footer_data = [[
    Paragraph("Generated by AI Ads Claude  ·  Claude Code Skills Package  ·  sandeepp@4xdigital.ai",
              ParagraphStyle("footer", parent=body, fontSize=7.5, textColor=WHITE, alignment=TA_CENTER))
]]
footer_tbl = Table(footer_data, colWidths=[W])
footer_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), BRAND),
    ("ROWPADDING", (0, 0), (-1, -1), 8),
]))
story.append(footer_tbl)

doc.build(story)
print(f"PDF saved to: {output_path}")
