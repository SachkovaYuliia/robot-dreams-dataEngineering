from unittest import TestCase, mock

from job1 import main


class MainFunctionTestCase(TestCase):

    @classmethod
    def setUpClass(cls):
        main.app.testing = True
        cls.client = main.app.test_client()

    def test_return_400_date_param_missed(self):
        resp = self.client.post(
            '/',
            json={
                'raw_dir': '/foo/bar/'
            }
        )
        self.assertEqual(400, resp.status_code)

    def test_return_400_raw_dir_param_missed(self):
        resp = self.client.post(
            '/',
            json={
                'date': "2022-01-01"
            }
        )
        self.assertEqual(400, resp.status_code)

    @mock.patch("job1.main.save_sales_to_local_disk")
    def test_save_sales_called(self, mock_func):
        fake_date = '1970-01-01'
        fake_raw_dir = '/foo/bar/'

        self.client.post(
            '/',
            json={
                'date': fake_date,
                'raw_dir': fake_raw_dir,
            }
        )

        mock_func.assert_called_with(
            date=fake_date,
            raw_dir=fake_raw_dir,
        )

    @mock.patch("job1.main.save_sales_to_local_disk")
    def test_return_201_when_ok(self, mock_func):
        mock_func.return_value = None

        resp = self.client.post(
            '/',
            json={
                'date': '2022-01-01',
                'raw_dir': '/foo/bar/'
            }
        )

        self.assertEqual(201, resp.status_code)
