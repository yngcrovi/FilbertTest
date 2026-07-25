"""XLSX report generation for order data."""

from typing import Any

import pandas as pd
from openpyxl.styles import Font


def save_order_report(
    products: list[dict[str, Any]],
    payment_info: str,
    shipping_info: str,
    tax: float,
    total: float,
    file_path: str = "result.xlsx",
) -> None:
    summary_data = {
        "Field": ["Payment Information", "Shipping Information", "Tax", "Total"],
        "Value": [payment_info, shipping_info, f"${tax:.2f}", f"${total:.2f}"],
    }
    df_summary = pd.DataFrame(summary_data)

    df_products = pd.DataFrame(products)
    df_products.columns = [col.capitalize() for col in df_products.columns]

    with pd.ExcelWriter(file_path, engine="openpyxl") as writer:
        df_summary.to_excel(writer, sheet_name="Order", index=False, startrow=0)
        df_products.to_excel(writer, sheet_name="Order", index=False, startrow=len(df_summary) + 3)

        ws = writer.sheets["Order"]
        section_row = len(df_summary) + 2
        ws.cell(row=section_row, column=1).value = "Products"
        ws.cell(row=section_row, column=1).font = Font(bold=True, size=12)
