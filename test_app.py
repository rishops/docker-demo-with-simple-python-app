import unittest
from main import app

class TestApp(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_hello(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode('utf-8'), 'Hello World')

    def test_unsafe(self):
        response = self.app.get('/unsafe?cmd=echo test')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode('utf-8'), 'Command executed')

    def test_random_country(self):
        response = self.app.get('/random_country')
        self.assertEqual(response.status_code, 200)
        country_name = response.data.decode('utf-8')
        self.assertGreater(len(country_name), 0)
        
        # Test randomness over a few iterations
        countries = set()
        for _ in range(10):
            res = self.app.get('/random_country')
            countries.add(res.data.decode('utf-8'))
        
        # It's statistically very likely to get more than one country in 10 tries 
        # given there are ~250 countries.
        self.assertGreater(len(countries), 1, "Should return more than one unique country name over 10 tries")

if __name__ == '__main__':
    unittest.main()
