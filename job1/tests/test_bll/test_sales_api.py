from unittest import TestCase, mock
from pathlib import Path

from job1.bll.sales_api import save_sales_to_local_disk


class SaveSalesToLocalDiskTestCase(TestCase):

    @mock.patch("job1.bll.sales_api.local_disk.save_to_disk")
    @mock.patch("job1.bll.sales_api.local_disk.prepare_directory")
    @mock.patch("job1.bll.sales_api.sales_api.get_sales")
    def test_bll_pipeline(self, mock_get_sales, mock_prepare, mock_save):
        date = "2022-08-09"
        raw_dir = "/tmp/raw/sales/2022-08-09"

        mock_get_sales.return_value = [{"x": 1}]

        save_sales_to_local_disk(date=date, raw_dir=raw_dir)

        mock_prepare.assert_called_once_with(raw_dir)
        mock_get_sales.assert_called_once_with(date)

        expected_path = Path(raw_dir) / f"sales_{date}.json"

        mock_save.assert_called_once_with(
            [{"x": 1}],
            expected_path.as_posix()
        )
