# -*- coding: utf-8 -*-
import os


def extract_data(cell):
    index = cell.index(':')
    if index > 0:
        return cell[index + 1:].strip()
    return None


def list_files(path_folder):
    archivos_excel = []
    for archivo in os.listdir(path_folder):
        if archivo.endswith('.xlsm'):
            archivos_excel.append(path_folder + archivo)
    return archivos_excel
