# -*- coding: utf-8 -*-
import warnings
from typing import Dict, Any

from openpyxl import load_workbook
from openpyxl.utils import range_boundaries

warnings.filterwarnings(
    "ignore",
    category=UserWarning,
    module="openpyxl"
)


class Excel:
    def __init__(self, filename: str, data_only=True):
        self.wb = load_workbook(filename=filename, data_only=data_only)
        self.wb.encoding = 'utf-8'
        self.sheets = self.wb.sheetnames
        self.ws = None

    def set_workbooks_sheet(self, index: int):
        self.ws = self.wb[self.sheets[index]]

    def set_workbooks_sheet_by_name(self, sheet_name: str):
        self.ws = self.wb[sheet_name]

    def workbooks_sheet_size(self):
        return len(self.sheets)

    def is_validate_data_number(self, numbers: list):
        for number in numbers:
            if not isinstance(number, (int, float)):
                return False
        return True

    def is_validate_data(self, *args):
        return all(isinstance(arg, (int, float)) for arg in args)

    def read_cells(self, row_index: int, key_column_mapping: Dict[str, int]) -> \
        Dict[str, Any]:
        data = {}
        for key, col_idx in key_column_mapping.items():
            val = self.ws.cell(row_index, col_idx).value
            data[key] = val
        return data

    def read_cells_by_name(self, key_column_mapping: Dict[str, str]) -> \
        Dict[str, Any]:
        data = {}
        for key, cell_name in key_column_mapping.items():
            val = self.ws[cell_name].value
            data[key] = val
        return data

    def read_cell(self, cell_name: str) -> Any:
        return self.ws[cell_name].value

    def read_range_coordinates(self, cell_name: str) -> Any:
        for rango in self.ws.merged_cells.ranges:
            if self.ws[cell_name].coordinate in rango:
                min_col, min_row, max_col, max_row = range_boundaries(
                    str(rango))
                return min_col, min_row, max_col, max_row
        return None
