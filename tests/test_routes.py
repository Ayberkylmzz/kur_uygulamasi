import unittest
from app import create_app

class TestRoutes(unittest.TestCase):
    def setUp(self):
        self.app = create_app().test_client()

    def test_index_route(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)

    def test_download_excel_requires_post(self):
        response = self.app.get('/download-excel')
        self.assertEqual(response.status_code, 405)