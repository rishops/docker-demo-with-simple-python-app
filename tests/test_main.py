import unittest
import json
from main import app

class MainTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_hello(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        # Using decode() to be compatible with Python 3 bytes response
        self.assertEqual(response.data.decode('utf-8'), 'Hello World')

    def test_random_toy(self):
        response = self.app.get('/random_toy')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data.decode('utf-8'))
        self.assertIn('toy', data)
        toys = ['Lego', 'Barbie', 'Hot Wheels', 'Play-Doh', 'Yo-yo']
        self.assertIn(data['toy'], toys)

if __name__ == '__main__':
    unittest.main()
