from unittest import TestCase, mock
from job2 import main

class MainFunctionTestCase(TestCase):

    @classmethod
    def setUpClass(cls):
        main.app.testing = True
        cls.client = main.app.test_client()

    @mock.patch("job2.main.save_json_to_avro")
    def test_return_400_if_missing_params(self, mock_func):
        resp = self.client.post("/", json={"stg_dir": "/tmp/stg"})
        self.assertEqual(resp.status_code, 400)

        resp = self.client.post("/", json={"raw_dir": "/tmp/raw"})
        self.assertEqual(resp.status_code, 400)

    @mock.patch("job2.main.save_json_to_avro")
    def test_save_json_to_avro_called(self, mock_func):
        raw_dir = "/tmp/raw"
        stg_dir = "/tmp/stg"
        self.client.post("/", json={"raw_dir": raw_dir, "stg_dir": stg_dir})

        mock_func.assert_called_once_with(raw_dir=raw_dir, stg_dir=stg_dir)

    @mock.patch("job2.main.save_json_to_avro")
    def test_return_201_when_all_ok(self, mock_func):
        raw_dir = "/tmp/raw"
        stg_dir = "/tmp/stg"
        resp = self.client.post("/", json={"raw_dir": raw_dir, "stg_dir": stg_dir})
        self.assertEqual(resp.status_code, 201)
