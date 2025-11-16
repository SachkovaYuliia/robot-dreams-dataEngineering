import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from job1.dal.local_disk import save_to_disk


class SaveToDiskTestCase(TestCase):

    def test_save_to_disk_creates_file(self):
        sample = [{"a": 1}]

        with TemporaryDirectory() as tmp:
            file_path = Path(tmp) / "output.json"
            save_to_disk(sample, file_path.as_posix())

            self.assertTrue(file_path.exists())

            with file_path.open("r", encoding="utf-8") as f:
                data = json.load(f)

            self.assertEqual(data, sample)

    def test_save_to_disk_invalid_input(self):
        with TemporaryDirectory() as tmp:
            file_path = Path(tmp) / "wrong.json"

            with self.assertRaises(ValueError):
                save_to_disk("invalid", file_path.as_posix())
