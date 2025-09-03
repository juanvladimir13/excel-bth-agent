# /mnt/Files/dti/projects/agent/centralizador-trimestral-agent/tests/excel/test_reader_centralizador_trimestral.py

import unittest
from unittest.mock import patch, MagicMock, mock_open

# This import is tricky. The project seems to be structured as a package.
# The tests will run from the root. So the import should work if the root is in PYTHONPATH.
from excel.reader_centralizador_trimestral import ReaderCentralizadorTrimestral

class TestReaderCentralizadorTrimestral(unittest.TestCase):

    def setUp(self):
        """Set up a mock config and a mock workbook for all tests."""
        # Mock configparser
        self.mock_config = {
            'centralizador': {
                'row_start': '2',
                'col_registro': '1',
                'col_ser': '2',
                'col_saber': '3',
                'col_hacer': '4',
                'col_decidir': '5',
                'col_ae': '6',
                'col_promedio': '7',
                'col_materia': '8',
                'row_materia': '1',
            }
        }
        
        # The configparser mock needs to handle getint
        config_parser_mock = MagicMock()
        config_parser_mock.getint.side_effect = lambda section, key: int(self.mock_config[section][key])
        
        # Patch configparser.ConfigParser to return our mock
        self.config_patcher = patch('configparser.ConfigParser')
        self.mock_config_parser_cls = self.config_patcher.start()
        self.mock_config_parser_cls.return_value = config_parser_mock
        
        # Patch the file reading for the config
        self.read_patcher = patch('builtins.open', mock_open(read_data=''))
        self.read_patcher.start()

        # Mock openpyxl workbook and worksheet
        self.mock_ws = MagicMock()
        mock_wb = MagicMock()
        mock_wb.active = self.mock_ws
        
        # Patch ExcelCentralizador's parent class or the workbook loading
        # Looking at the code, ReaderCentralizadorTrimestral inherits from ExcelCentralizador
        # which likely loads the workbook. Let's patch the parent's __init__ to avoid file IO.
        self.excel_centralizador_patcher = patch('excel.excel_centralizador.ExcelCentralizador.__init__')
        self.mock_excel_centralizador_init = self.excel_centralizador_patcher.start()
        
        # Instantiate the class under test
        self.reader = ReaderCentralizadorTrimestral('dummy_filename.xlsm')
        self.reader.ws = self.mock_ws # Manually assign the mocked worksheet

    def tearDown(self):
        """Stop all patches."""
        self.config_patcher.stop()
        self.read_patcher.stop()
        self.excel_centralizador_patcher.stop()

    def test_init_loads_config(self):
        """Test if __init__ correctly loads configuration."""
        self.assertEqual(self.reader.row_start, 2)
        self.assertEqual(self.reader.col_registro, 1)
        self.assertEqual(self.reader.col_materia, 8)
        # No need to test all, just a sample to confirm it works

    def test_is_validate_data(self):
        """Test the data validation logic."""
        self.assertTrue(self.reader.is_validate_data(10, 20.5, 30, 40, 5, 95.5))
        self.assertFalse(self.reader.is_validate_data(10, 'invalid', 30, 40, 5, 95.5))
        self.assertFalse(self.reader.is_validate_data(10, None, 30, 40, 5, 95.5))

    def test_load_materia_docente(self):
        """Test extraction of materia/docente ID."""
        mock_cell = MagicMock()
        self.reader.ws.cell.return_value = mock_cell

        mock_cell.value = "123 - Algebra"
        self.assertEqual(self.reader.load_materia_docente(), 123)
        
        mock_cell.value = "  123 - Algebra"
        self.assertEqual(self.reader.load_materia_docente(), 123)
        
        mock_cell.value = "123- Algebra"
        self.assertEqual(self.reader.load_materia_docente(), 123)

        mock_cell.value = "Fisica - 456"
        self.assertEqual(self.reader.load_materia_docente(), 0)
        
        mock_cell.value = "123 Fisica - 456"
        self.assertEqual(self.reader.load_materia_docente(), 123)

        mock_cell.value = "Biologia"
        self.assertEqual(self.reader.load_materia_docente(), 0)

        mock_cell.value = ""
        self.assertEqual(self.reader.load_materia_docente(), 0)
        
        mock_cell.value = None
        self.assertEqual(self.reader.load_materia_docente(), 0)

    def test_load_students_valid(self):
        """Test loading valid student data from the mock worksheet."""
        # Define the data for the mock worksheet
        mock_data = {
            # (row, col): value
            (2, 1): 'REG-001', (2, 2): 30.5, (2, 3): 35, (2, 4): 20, (2, 5): 10, (2, 6): 4, (2, 7): 99.5,
            (3, 1): 'REG-002', (3, 2): 'invalid', (3, 3): 30, (3, 4): 25, (3, 5): 5, (3, 6): 5, (3, 7): 0,
            (4, 1): 'REG-003', (4, 2): 25, (4, 3): 25, (4, 4): 25, (4, 5): 25, (4, 6): 0, (4, 7): 100,
            (5, 1): None, # End of data
        }

        def cell_side_effect(row, column):
            mock_cell = MagicMock()
            mock_cell.value = mock_data.get((row, column))
            return mock_cell
        
        self.reader.ws.cell.side_effect = cell_side_effect

        # Call the function
        self.reader.load_students_valid()
        students = self.reader.get_students()

        # Assertions
        self.assertEqual(len(students), 2) # Should skip the invalid row

        # Check student 1
        self.assertEqual(students[0]['registro'], 'REG-001')
        self.assertEqual(students[0]['ser'], 31) # math.floor(30.5 + 0.5) = 31
        self.assertEqual(students[0]['saber'], 35)
        self.assertEqual(students[0]['hacer'], 20)
        self.assertEqual(students[0]['decidir'], 10)
        self.assertEqual(students[0]['autoevaluacion'], 4)
        self.assertEqual(students[0]['promedio'], 100) # 31 + 35 + 20 + 10 + 4

        # Check student 2 (originally from row 4)
        self.assertEqual(students[1]['registro'], 'REG-003')
        self.assertEqual(students[1]['ser'], 25)
        self.assertEqual(students[1]['promedio'], 100) # 25 + 25 + 25 + 25 + 0

if __name__ == '__main__':
    unittest.main()
