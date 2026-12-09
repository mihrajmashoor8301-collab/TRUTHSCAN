"""
Evidence Report Module
Generates a PDF report from analysis results using ReportLab.
"""

import io
import os
from datetime import datetime

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
)


def generate_report(
    results: list[dict], filename: str = "TRUTHSCAN_Report.pdf"
) -> bytes:
    """
    Generate a PDF report from analysis results.

    Args:
        results: list of dicts, each containing:
            - filename: str
            - sha256: str
            - module: str ("Image", "Video", "Audio")
            - observations: list of str
            - metadata: dict (optional)
            - extra: dict (optional)
        filename: output filename

    Returns:
        PDF file as bytes.
    """
    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=2 * cm,
        rightMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "TitleCustom",
        parent=styles["Title"],
        fontSize=22,
        spaceAfter=6,
        textColor=colors.HexColor("#1a237e"),
    )
    heading_style = ParagraphStyle(
        "HeadingCustom",
        parent=styles["Heading2"],
        fontSize=14,
        spaceAfter=4,
        textColor=colors.HexColor("#283593"),
    )
    normal_style = styles["Normal"]
    small_style = ParagraphStyle(
        "Small",
        parent=normal_style,
        fontSize=8,
        textColor=colors.HexColor("#666666"),
    )

    story = []

    # Header
    story.append(Paragraph("TRUTHSCAN AI", title_style))
    story.append(
        Paragraph(
            "AI-Assisted Deepfake Screening &amp; Digital Forensics", styles["Normal"]
        )
    )
    story.append(Spacer(1, 6))
    story.append(
        Paragraph(
            "<b>Demonstration Report — not a certified forensic report.</b>",
            styles["Heading3"],
        )
    )
    story.append(Spacer(1, 10))
    story.append(
        Paragraph(
            f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", normal_style
        )
    )
    story.append(Spacer(1, 12))

    # Results
    if results:
        for i, result in enumerate(results):
            story.append(
                Paragraph(
                    f"File {i + 1}: {result.get('filename', 'Unknown')}", heading_style
                )
            )

            data = []
            data.append(["Field", "Value"])
            data.append(["Module", result.get("module", "N/A")])
            data.append(["SHA-256", result.get("sha256", "N/A")[:48] + "..."])

            if result.get("metadata"):
                for key, value in list(result["metadata"].items())[:10]:
                    data.append([key, str(value)[:50]])

            if result.get("extra"):
                for key, value in result["extra"].items():
                    data.append([key, str(value)[:50]])

            table = Table(data, colWidths=[5 * cm, 10 * cm])
            table.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8eaf6")),
                        ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#283593")),
                        ("FONTSIZE", (0, 0), (-1, -1), 9),
                        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
                        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                        (
                            "ROWBACKGROUNDS",
                            (0, 1),
                            (-1, -1),
                            [colors.white, colors.HexColor("#f5f5f5")],
                        ),
                    ]
                )
            )
            story.append(table)
            story.append(Spacer(1, 8))

            # Observations
            story.append(Paragraph("Observations:", heading_style))
            obs_text = "<br/>".join(f"• {o}" for o in result.get("observations", []))
            story.append(Paragraph(obs_text, normal_style))
            story.append(Spacer(1, 12))
    else:
        story.append(Paragraph("No analysis results recorded.", normal_style))

    # Footer disclaimer
    story.append(Spacer(1, 20))
    story.append(
        Paragraph(
            "<b>LIMITATIONS:</b> Metadata, ELA, waveform and frame comparisons do not prove "
            "that a file is genuine or fake. SHA-256 detects changes relative to a recorded "
            "hash; it does not establish authorship or truthfulness. This report is generated "
            "by an educational demonstration tool and carries no evidentiary weight.",
            small_style,
        )
    )
    story.append(Spacer(1, 10))
    story.append(
        Paragraph(
            "TRUTHSCAN AI | MES College of Engineering, Kuttippuram | CLICK Conclave 2026",
            small_style,
        )
    )

    doc.build(story)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes
