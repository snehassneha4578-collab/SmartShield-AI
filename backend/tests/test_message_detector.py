import unittest

from app.services.message_detector import analyze_message


class MessageDetectorTests(unittest.TestCase):

    def test_otp_request_detected(self):
        result = analyze_message(
            "Your OTP is required. Share your verification code immediately."
        )
        self.assertIn(result["risk_level"], ["Medium", "High"])
        self.assertTrue(result["evidence"])

    def test_payment_demand_detected(self):
        result = analyze_message(
            "Send money now to receive your prize."
        )
        self.assertTrue(result["evidence"])

    def test_empty_message_rejected(self):
        with self.assertRaises(ValueError):
            analyze_message("   ")

    def test_score_is_bounded(self):
        result = analyze_message(
            "Urgent OTP password bank details send money now "
            "https://example.com account blocked"
        )
        self.assertGreaterEqual(result["risk_score"], 0)
        self.assertLessEqual(result["risk_score"], 100)


if __name__ == "__main__":
    unittest.main()
