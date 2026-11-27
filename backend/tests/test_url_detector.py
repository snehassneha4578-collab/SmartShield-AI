import unittest

from app.services.url_detector import analyze_url


class URLDetectorTests(unittest.TestCase):

    def test_http_url_detected(self):
        result = analyze_url("http://example.com/login")
        self.assertTrue(result["evidence"])
        self.assertGreater(result["risk_score"], 0)

    def test_ip_address_detected(self):
        result = analyze_url("http://192.0.2.10/login")
        indicators = [item["indicator"] for item in result["evidence"]]
        self.assertIn("IP-based host", indicators)

    def test_shortener_detected(self):
        result = analyze_url("https://bit.ly/example")
        indicators = [item["indicator"] for item in result["evidence"]]
        self.assertIn("URL shortener", indicators)

    def test_https_domain_accepted(self):
        result = analyze_url("https://example.com")
        self.assertEqual(result["url"], "https://example.com")
        self.assertGreaterEqual(result["risk_score"], 0)

    def test_empty_url_rejected(self):
        with self.assertRaises(ValueError):
            analyze_url(" ")

    def test_unsupported_scheme_rejected(self):
        with self.assertRaises(ValueError):
            analyze_url("ftp://example.com/file")

    def test_score_is_bounded(self):
        result = analyze_url(
            "http://user:pass@192.0.2.10:8080/a%20b%20c"
        )
        self.assertGreaterEqual(result["risk_score"], 0)
        self.assertLessEqual(result["risk_score"], 100)


if __name__ == "__main__":
    unittest.main()
