# -*- coding: utf-8 -*-
from openpyxl import load_workbook


class ExcelExamen:
    def __init__(self, filename):
        self.wb = load_workbook(filename=filename, data_only=True)
        self.wb.encoding = 'utf-8'
        self.sheets = self.wb.sheetnames
