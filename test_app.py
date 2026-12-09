
import unittest

from app import app


class StudentInternshipTests(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    # Test 1: Check dashboard
    def test_home_page(self):

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

    # Test 2: Check student prediction
    def test_prediction(self):

        student = {
            "technical": 85,
            "coding": 80,
            "projects": 4,
            "communication": 75
        }

        response = self.client.post(
            "/predict",
            json=student
        )

        self.assertEqual(response.status_code, 200)

        result = response.get_json()

        self.assertIn("readiness", result)
        self.assertIn("confidence", result)
        self.assertIn("recommendations", result)

    # Test 3: Check invalid input
    def test_invalid_prediction(self):

        student = {
            "technical": 150,
            "coding": 80,
            "projects": 3,
            "communication": 70
        }

        response = self.client.post(
            "/predict",
            json=student
        )

        self.assertEqual(response.status_code, 400)

    # Test 4: Check missing input
    def test_missing_input(self):

        response = self.client.post(
            "/predict",
            json={"technical": 80}
        )

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
