import cv2
import easyocr
import re

reader = easyocr.Reader(['en'])


def clean_text(text):
    return re.sub(r'[^A-Z0-9]', '', text.upper())


def ocr_from_image(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    result = reader.readtext(gray)

    if not result:
        return ("", 0.0)

    text = clean_text(result[0][1])
    conf = result[0][2]

    return (text, conf)