"""XLSX report generation — two sheets with currency formatting."""

import logging
from pathlib import Path

import pandas as pd
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter

from src.models.order import Order


class XlsxExporter:
    CURRENCY_FORMAT = '$#,##0.00'

    def __init__(self, file_path: str = "output/result.xlsx") -> None:
        self.file_path = file_path
        self.logger = logging.getLogger(self.__class__.__name__)

    def export(self, order: Order) -> None:
        Path(self.file_path).parent.mkdir(parents=True, exist_ok=True)

        summary_data = {
            "Field": ["Payment Information", "Shipping Information", "Tax", "Total"],
            "Value": [order.payment_info, order.shipping_info, order.tax, order.total],
        }
        df_summary = pd.DataFrame(summary_data)

        products_list = [
            {"Name": p.name, "Description": p.description, "Price": p.price}
            for p in order.products
        ]
        df_products = pd.DataFrame(products_list)

        with pd.ExcelWriter(self.file_path, engine="openpyxl") as writer:
            df_summary.to_excel(writer, sheet_name="Order Summary", index=False, startrow=0)
            df_products.to_excel(writer, sheet_name="Products", index=False, startrow=0)

            ws_summary = writer.sheets["Order Summary"]
            self._style_header(ws_summary, 1, 2)

            for row in range(2, ws_summary.max_row + 1):
                field_cell = ws_summary.cell(row=row, column=1)
                val_cell = ws_summary.cell(row=row, column=2)
                val_cell.alignment = Alignment(horizontal="right")
                if field_cell.value in ("Tax", "Total"):
                    val_cell.number_format = self.CURRENCY_FORMAT

            self._auto_width(ws_summary)

            ws_products = writer.sheets["Products"]
            self._style_header(ws_products, 1, 3)

            for row in range(2, ws_products.max_row + 1):
                price_cell = ws_products.cell(row=row, column=3)
                price_cell.number_format = self.CURRENCY_FORMAT
                price_cell.alignment = Alignment(horizontal="right")

            self._auto_width(ws_products)

        self.logger.info("XLSX saved: %s", self.file_path)

    @staticmethod
    def _auto_width(ws) -> None:
        for col_cells in ws.columns:
            max_len = 0
            col_letter = get_column_letter(col_cells[0].column)
            for cell in col_cells:
                try:
                    val = str(cell.value) if cell.value is not None else ""
                    max_len = max(max_len, len(val))
                except Exception:
                    pass
            ws.column_dimensions[col_letter].width = min(max_len + 3, 60)

    @staticmethod
    def _style_header(ws, row: int, col_count: int) -> None:
        bold = Font(bold=True, size=11)
        for col in range(1, col_count + 1):
            cell = ws.cell(row=row, column=col)
            cell.font = bold
            cell.alignment = Alignment(horizontal="center")
