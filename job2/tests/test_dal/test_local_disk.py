import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from job2.dal.local_disk import prepare_directory, save_to_disk

class LocalDiskDalTestCase(TestCase):

    def test_prepare_directory_creates_empty_dir(self):
        with TemporaryDirectory() as tmp:
            test_dir = Path(tmp) / "test_dir"
            test_dir.mkdir()
            file = test_dir / "dummy.json"
            file.write_text("test")
            self.assertTrue(file.exists())

            prepare_directory(test_dir.as_posix())
            self.assertTrue(test_dir.exists())
            self.assertFalse(any(test_dir.iterdir()))  

    def test_save_to_disk_creates_file_with_data(self):
        sample = [{"a": 1, "b": 2}]
        with TemporaryDirectory() as tmp:
            file_path = Path(tmp) / "output.json"
            save_to_disk(sample, file_path.as_posix())

            self.assertTrue(file_path.exists())

            with file_path.open("r", encoding="utf-8") as f:
                data = json.load(f)
            self.assertEqual(data, sample)

    def test_save_to_disk_raises_on_invalid_input(self):
        with TemporaryDirectory() as tmp:
            file_path = Path(tmp) / "wrong.json"
            with self.assertRaises(ValueError):
                save_to_disk("not a list", file_path.as_posix())