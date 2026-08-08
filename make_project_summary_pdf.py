from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = BASE_DIR / "Silver_Tracker_Project_Summary.pdf"


def build_pdf(output_file: Path = OUTPUT_FILE) -> Path:
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="TitleCustom",
            parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=24,
            leading=28,
            textColor=colors.HexColor("#0f172a"),
            alignment=TA_LEFT,
            spaceAfter=14,
        )
    )
    styles.add(
        ParagraphStyle(
            name="HeadingCustom",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=14,
            leading=18,
            textColor=colors.HexColor("#1d4ed8"),
            spaceBefore=8,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="BodyCustom",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=15,
            textColor=colors.HexColor("#111827"),
            spaceAfter=5,
        )
    )
    styles.add(
        ParagraphStyle(
            name="MonoCustom",
            parent=styles["BodyText"],
            fontName="Courier",
            fontSize=9.5,
            leading=13,
            textColor=colors.HexColor("#111827"),
            leftIndent=10,
            spaceAfter=5,
        )
    )

    doc = SimpleDocTemplate(
        str(output_file),
        pagesize=A4,
        rightMargin=0.6 * inch,
        leftMargin=0.6 * inch,
        topMargin=0.65 * inch,
        bottomMargin=0.65 * inch,
    )

    story = []
    story.append(Paragraph("Silver Tracker Project Summary", styles["TitleCustom"]))
    story.append(
        Paragraph(
            "A real-time silver monitoring project that tracks price action, finds key trading levels, and generates daily reports with charted buy, sell, breakout, and breakdown points.",
            styles["BodyCustom"],
        )
    )
    story.append(Spacer(1, 8))

    overview = [
        ["Project", "Silver Tracker"],
        ["Purpose", "Monitor silver prices and highlight actionable levels"],
        ["Data Sources", "Yahoo Finance price history and Google News RSS"],
        ["Outputs", "HTML report, text summary, optional email alert"],
    ]
    table = Table(overview, colWidths=[1.5 * inch, 4.75 * inch])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dbeafe")),
                ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),
                ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#0f172a")),
                ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("BOX", (0, 0), (-1, -1), 0.75, colors.HexColor("#cbd5e1")),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    story.append(table)
    story.append(Spacer(1, 10))

    sections = [
        (
            "What Is Done In This Project",
            [
                "Fetches the latest daily silver price data and keeps a short price history for analysis.",
                "Calculates support and resistance from recent trading ranges.",
                "Derives buy, sell, breakout, and breakdown trigger levels in dollar terms.",
                "Builds a graphical HTML report that plots the price line and marks all key levels.",
                "Collects recent silver-related headlines to keep the report connected to market news.",
                "Can optionally send the summary through email when SMTP credentials are configured.",
            ],
        ),
        (
            "How To Run It",
            [
                "Open PowerShell in the project root folder: c:\\Users\\Shrey Jain\\Desktop\\New folder\\SHREYS SUMMER PROJECTS\\silver",
                "Run one live check with: C:/Users/Shrey Jain/AppData/Local/Python/pythoncore-3.14-64/python.exe run_tracker.py --once",
                "For repeated checking, use: C:/Users/Shrey Jain/AppData/Local/Python/pythoncore-3.14-64/python.exe run_tracker.py --watch 60",
                "After running, open the generated report in the reports folder to see the chart and levels.",
            ],
        ),
        (
            "Files And Outputs",
            [
                "run_tracker.py is the main entry point.",
                "reports/silver_report_YYYY-MM-DD.html is the main visual report.",
                "reports/latest_report.txt stores the latest plain-text summary.",
                ".env.example lists the optional environment variables for alerts and customization.",
            ],
        ),
    ]

    for heading, bullets in sections:
        story.append(Paragraph(heading, styles["HeadingCustom"]))
        for bullet in bullets:
            story.append(Paragraph(f"• {bullet}", styles["BodyCustom"]))

    story.append(Spacer(1, 6))
    story.append(Paragraph("Key Technical Notes", styles["HeadingCustom"]))
    notes = [
        "Support and resistance are derived from recent trading ranges, while the buy/sell and breakout/breakdown points are calculated around those levels with a small ATR-based buffer.",
        "The project is intentionally lightweight and runs with standard Python plus ReportLab for PDF generation.",
        "Email alerts are optional and stay off unless SMTP settings are configured.",
    ]
    for note in notes:
        story.append(Paragraph(f"• {note}", styles["BodyCustom"]))

    story.append(Spacer(1, 10))
    story.append(
        Paragraph(
            "This document is a project summary and a run guide, so it can be shared directly with anyone who needs to understand or launch the tracker.",
            styles["BodyCustom"],
        )
    )

    doc.build(story)
    return output_file


if __name__ == "__main__":
    pdf_path = build_pdf()
    print(pdf_path)
