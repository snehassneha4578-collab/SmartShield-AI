from io import BytesIO

import pytesseract
from PIL import Image, UnidentifiedImageError
from pytesseract import TesseractNotFoundError


MAX_IMAGE_BYTES = 5 * 1024 * 1024
MAX_IMAGE_PIXELS = 20_000_000
ALLOWED_FORMATS = {"PNG", "JPEG", "WEBP"}


def extract_text_from_image(image_data: bytes) -> str:
    if not image_data:
        raise ValueError("The uploaded image is empty.")

    if len(image_data) > MAX_IMAGE_BYTES:
        raise ValueError("Image exceeds the 5 MB upload limit.")

    try:
        with Image.open(BytesIO(image_data)) as image:
            if image.format not in ALLOWED_FORMATS:
                raise ValueError("Only PNG, JPEG and WebP images are supported.")

            if image.width * image.height > MAX_IMAGE_PIXELS:
                raise ValueError("Image dimensions are too large.")

            image.verify()

        with Image.open(BytesIO(image_data)) as image:
            image.load()
            prepared_image = image.convert("RGB")

    except (UnidentifiedImageError, OSError) as error:
        raise ValueError("The uploaded file is not a valid supported image.") from error

    try:
        extracted_text = pytesseract.image_to_string(
            prepared_image,
            lang="eng",
            timeout=15
        )
    except TesseractNotFoundError as error:
        raise RuntimeError(
            "OCR engine is not installed or is not available in PATH."
        ) from error

    if not extracted_text.strip():
        raise ValueError("No readable text was detected in the image.")

    return extracted_text.strip()
