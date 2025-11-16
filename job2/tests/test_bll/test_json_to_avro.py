"""
Tests lockal_disk
"""
from unittest import TestCase
from pathlib import Path
from tempfile import TemporaryDirectory
from job2.dal.local_disk import save_to_disk, prepare_directory

class JsonToAvroDALTestCase(TestCase):

    def test_prepare_directory_creates_dir(self):
        with TemporaryDirectory() as tmp:
            dir_path = Path(tmp) / "subdir"
            prepare_directory(dir_path)
            self.assertTrue(dir_path.exists())

    def test_save_avro_creates_file(self):
        with TemporaryDirectory() as tmp:
            file_path = Path(tmp) / "sales_test.avro"
            fake_data = [{"x": 1}]
            save_to_disk(fake_data, file_path.as_posix())
            self.assertTrue(file_path.exists())
