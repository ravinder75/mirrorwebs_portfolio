"""
Mirrorwebs Web API — Simplified End-to-End Verification Test.
"""

import sys
import unittest
import requests

BASE_URL = "http://127.0.0.1:8000"


class TestMirrorwebsAPI(unittest.TestCase):
    """Test suite for validating simplified Contact Submission API."""

    def test_01_root(self):
        """Verify the service status root endpoint."""
        response = requests.get(f"{BASE_URL}/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "online")

    def test_02_submit_contact(self):
        """Verify contact form submission and response mapping."""
        payload = {
            "first_name": "Antigravity",
            "last_name": "Test",
            "email": "test@mirrorwebs.com",
            "subject": "Direct Contact Form Test",
            "message": "This is a direct contact test message to be saved in the DB and emailed."
        }
        response = requests.post(f"{BASE_URL}/api/contact", json=payload)
        self.assertEqual(response.status_code, 201)
        
        data = response.json()
        self.assertEqual(data["first_name"], "Antigravity")
        self.assertEqual(data["last_name"], "Test")
        self.assertEqual(data["email"], "test@mirrorwebs.com")
        self.assertEqual(data["subject"], "Direct Contact Form Test")
        self.assertEqual(data["message"], "This is a direct contact test message to be saved in the DB and emailed.")
        self.assertIn("id", data)
        self.assertEqual(data["status"], "unread")
        
        print(f"POST /api/contact test successfully passed! Submission ID: {data['id']}")


if __name__ == "__main__":
    try:
        requests.get(BASE_URL)
    except requests.exceptions.ConnectionError:
        print(f"Error: The API server is not running at {BASE_URL}. Please start the backend first.")
        sys.exit(1)
        
    unittest.main()
