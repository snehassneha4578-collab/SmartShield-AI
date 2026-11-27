import unittest
from io import BytesIO
from unittest.mock import patch

from PIL import Image
from pytesseract import TesseractNotFoundError

from app.services.image_ocr import extract_text_from_image


def make_image(image_format="PNG"):
    buffer = BytesIO()
    Image.new("RGB", (100, 50), "white").save(buffer, format=image_format)
    return buffer.getvalue()


class ImageOCRTests(unittest.TestCase):

    def test_empty_image_rejected(self):
        with self.assertRaisesRegex(ValueError, "empty"):
            extract_text_from_image(b"")

    def test_invalid_image_rejected(self):
        with self.assertRaisesRegex(ValueError, "valid supported image"):
            extract_text_from_image(b"not an image")

    def test_unsupported_format_rejected(self):
        with self.assertRaisesRegex(ValueError, "Only PNG"):
            extract_text_from_image(make_image("GIF"))

    def test_oversized_image_rejected(self):
        with self.assertRaisesRegex(ValueError, "5 MB"):
            extract_text_from_image(b"x" * (5 * 1024 * 1024 + 1))

    @patch("app.services.image_ocr.pytesseract.image_to_string")
    def test_successful_text_extraction(self, mock_ocr):
        mock_ocr.return_value = "  URGENT: Share your OTP  "
        result = extract_text_from_image(make_image())
        self.assertEqual(result, "URGENT: Share your OTP")

    @patch("app.services.image_ocr.pytesseract.image_to_string")
    def test_no_readable_text_rejected(self, mock_ocr):
        mock_ocr.return_value = "   "
        with self.assertRaisesRegex(ValueError, "No readable text"):
            extract_text_from_image(make_image())

    @patch("app.services.image_ocr.pytesseract.image_to_string")
    def test_missing_tesseract_reported(self, mock_ocr):
        mock_ocr.side_effect = TesseractNotFoundError()
        with self.assertRaisesRegex(RuntimeError, "OCR engine is not installed"):
            extract_text_from_image(make_image())


if __name__ == "__main__":
    unittest.main()
