# -*- coding: utf-8 -*-
from openpyxl import load_workbook


class ExcelCentralizador():
    def __init__(self, filename, data_only=True):
        self.wb = load_workbook(filename=filename, data_only=data_only)
        self.wb.encoding = 'utf-8'
        self.sheets = self.wb.sheetnames

    def set_workbooks_sheet(self, index):
        self.ws = self.wb[self.sheets[index]]

    def workbooks_sheet_size(self):
        return len(self.sheets)
