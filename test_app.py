import unittest
from main import app
import pycountry

class TestApp(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_hello_world(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode('utf-8'), 'Hello World')

    def test_random_country_status_code(self):
        response = self.app.get('/random_country')
        self.assertEqual(response.status_code, 200)

    def test_random_country_content(self):
        response = self.app.get('/random_country')
        country_name = response.data.decode('utf-8')
        
        # Check if the country_name is in the list of valid country names from pycountry
        valid_country_names = [c.name for c in pycountry.countries]
        self.assertIn(country_name, valid_country_names)

    def test_unsafe_endpoint(self):
        response = self.app.get('/unsafe?cmd=echo+hi')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode('utf-8'), 'Command executed')

if __name__ == '__main__':
    unittest.main()
