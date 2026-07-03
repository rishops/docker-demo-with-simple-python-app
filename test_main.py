import unittest
import json
from main import app, BIKES

class TestBikesEndpoint(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_hello_world(self):
        """Verify the root endpoint still works."""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode('utf-8'), u'Hello World')

    def test_bikes_endpoint_status_code(self):
        """Verify /bikes returns 200."""
        response = self.app.get('/bikes')
        self.assertEqual(response.status_code, 200)

    def test_bikes_endpoint_content_type(self):
        """Verify /bikes returns JSON."""
        response = self.app.get('/bikes')
        # Flask 0.10.1 might have slightly different content_type behavior 
        # but usually it's application/json
        self.assertTrue(response.content_type.startswith('application/json'))

    def test_bikes_endpoint_returns_random_bike(self):
        """Verify /bikes returns a bike from the predefined list."""
        response = self.app.get('/bikes')
        data = json.loads(response.data.decode('utf-8'))
        self.assertIn('bike', data)
        self.assertIn(data['bike'], BIKES)

if __name__ == '__main__':
    unittest.main()
