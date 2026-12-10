import unittest
import requests
import time

BASE_URL = "http://127.0.0.1:3000"


class TestExpressApplication(unittest.TestCase):

    def test_homepage(self):
        response = requests.get(BASE_URL)
        self.assertEqual(response.status_code, 200)

    def test_hello_api(self):
        response = requests.get(f"{BASE_URL}/api/hello")
        self.assertEqual(response.status_code, 200)

    def test_students_api(self):
        response = requests.get(f"{BASE_URL}/api/students")
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
