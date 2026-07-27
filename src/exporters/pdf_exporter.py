"""PDF report generation using reportlab."""

import logging
from pathlib import Path
from typing import List

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from src.models.order import Order
from src.models.product import Product
from src.services.order_validator import ValidationResult


class PdfExporter:
    def __init__(self, file_path: str = "output/result.pdf") -> None:
        self.file_path = file_path
        self.logger = logging.getLogger(self.__class__.__name__)

    def export(self, order: Order, validation: ValidationResult) -> None:
        Path(self.file_path).parent.mkdir(parents=True, exist_ok=True)
        doc = SimpleDocTemplate(self.file_path, pagesize=A4)
        styles = getSampleStyleSheet()
        elements: list = []

        elements.append(Paragraph("Order Report", styles["Title"]))
        elements.append(Spacer(1, 6 * mm))

        elements.append(Paragraph("Order Summary", styles["Heading2"]))
        elements.append(Spacer(1, 3 * mm))

        summary_data = [
            ["Field", "Value"],
            ["Payment Information", order.payment_info],
            ["Shipping Information", order.shipping_info],
            ["Tax", f"${order.tax:.2f}"],
            ["Total", f"${order.total:.2f}"],
        ]
        summary_table = Table(summary_data, colWidths=[100 * mm, 80 * mm])
        summary_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2F5496")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 10),
            ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
            ("FONTSIZE", (0, 1), (-1, -1), 9),
            ("ALIGN", (1, 0), (-1, -1), "RIGHT"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]))
        elements.append(summary_table)
        elements.append(Spacer(1, 6 * mm))

        elements.append(Paragraph("Products", styles["Heading2"]))
        elements.append(Spacer(1, 3 * mm))

        cell_style = styles["Normal"]
        cell_style.fontName = "Helvetica"
        cell_style.fontSize = 8
        cell_style.leading = 10
        products_data = [["Name", "Description", "Price"]]
        for p in order.products:
            products_data.append([
                Paragraph(p.name, cell_style),
                Paragraph(p.description, cell_style),
                Paragraph(f"${p.price:.2f}", cell_style),
            ])

        products_table = Table(products_data, colWidths=[50 * mm, 105 * mm, 25 * mm])
        products_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2F5496")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 9),
            ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
            ("FONTSIZE", (0, 1), (-1, -1), 8),
            ("ALIGN", (2, 0), (-1, -1), "RIGHT"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ]))
        elements.append(products_table)
        elements.append(Spacer(1, 6 * mm))

        validation_color = colors.HexColor("#2E7D32") if validation.status == "PASSED" else colors.HexColor("#C62828")
        elements.append(Paragraph("Validation", styles["Heading2"]))
        elements.append(Spacer(1, 2 * mm))
        elements.append(Paragraph(
            f'Status: <font color="{validation_color.hexval()}"><b>{validation.status}</b></font>',
            styles["Normal"],
        ))
        elements.append(Paragraph(validation.message, styles["Normal"]))

        doc.build(elements)
        self.logger.info("PDF saved: %s", self.file_path)
