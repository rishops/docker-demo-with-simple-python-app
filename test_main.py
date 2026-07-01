import unittest
import json
from main import app

class TestMain(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_hello(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode('utf-8'), 'Hello World')

    def test_unsafe(self):
        response = self.app.get('/unsafe?cmd=echo+hello')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode('utf-8'), 'Command executed')

    def test_random_cities(self):
        response = self.app.get('/random_cities')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content_type, 'application/json')
        
        data = json.loads(response.data.decode('utf-8'))
        self.assertIn('city', data)
        
        lebanese_cities = [
            'Beirut', 'Tripoli', 'Sidon', 'Tyre', 'Byblos', 'Nabatieh', 'Jounieh'
        ]
        self.assertIn(data['city'], lebanese_cities)

if __name__ == '__main__':
    unittest.main()
