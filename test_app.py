import unittest
import os
import shlex
from main import app

class TestApp(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_hello(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode('utf-8'), 'Hello World')

    def test_unsafe_simple(self):
        # This should still work
        response = self.app.get('/unsafe?cmd=echo+hello')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode('utf-8'), 'Command executed')

    def test_unsafe_quoted(self):
        # Verify shlex.split handles quotes correctly
        response = self.app.get('/unsafe?cmd=echo+"hello+world"')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode('utf-8'), 'Command executed')

    def test_unsafe_injection_mitigated(self):
        injection_file = 'injection_success'
        if os.path.exists(injection_file):
            os.remove(injection_file)
        
        # If shell=True, this would create the file.
        # With shlex.split and shell=False, 'echo' will just receive the rest as arguments.
        cmd = 'echo hello; touch ' + injection_file
        response = self.app.get('/unsafe?cmd=' + cmd)
        self.assertEqual(response.status_code, 200)
        
        self.assertFalse(os.path.exists(injection_file), "Shell injection was successful! File created.")
        
        # Cleanup
        if os.path.exists(injection_file):
            os.remove(injection_file)

if __name__ == '__main__':
    unittest.main()
