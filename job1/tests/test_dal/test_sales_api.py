import os
from unittest import TestCase, mock

from job1.dal.sales_api import get_sales


class GetSalesTestCase(TestCase):

    @mock.patch("job1.dal.sales_api.requests.get")
    def test_get_sales_pagination(self, mock_get):
        os.environ["API_AUTH_TOKEN"] = "TEST"

        mock_get.side_effect = [
            mock.Mock(
                status_code=200,
                json=lambda: {
                    "items": [{"x": 1}],
                    "next_page": "next-url"
                }
            ),
            mock.Mock(
                status_code=200,
                json=lambda: {
                    "items": [{"x": 2}],
                    "next_page": None
                }
            )
        ]

        result = get_sales("2022-01-01")

        self.assertEqual(result, [{"x": 1}, {"x": 2}])
    
    @mock.patch.dict("os.environ", {}, clear=True)
    def test_get_sales_missing_token(self):
        if "API_AUTH_TOKEN" in os.environ:
            del os.environ["API_AUTH_TOKEN"]

        with self.assertRaises(RuntimeError):
            get_sales("2022-01-01")
