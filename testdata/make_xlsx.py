"""Regenerate the synthetic Excel data files."""
from pathlib import Path

from openpyxl import Workbook

d = Path(__file__).parent


def write(name, header, rows):
    wb = Workbook()
    ws = wb.active
    ws.append(header)
    for r in rows:
        ws.append(r)
    wb.save(d / name)


write("herokuapp_inputs.xlsx", ["case", "value", "expected"],
      [("integer", "42", "42"), ("negative", "-7", "-7"), ("zero", "0", "0")])
write("saucedemo_checkout.xlsx", ["case", "first", "last", "zip", "expected"],
      [("complete", "Ada", "Lovelace", "12345", "Thank you for your order!"),
       ("missing_first", "", "Lovelace", "12345", "First Name is required"),
       ("missing_zip", "Ada", "Lovelace", "", "Postal Code is required")])
