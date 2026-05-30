import re
import mss
from PIL import Image, ImageEnhance, ImageFilter
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

CARD_MAP = {
    'A': 1, '2': 2, '3': 3, '4': 4, '5': 5,
    '6': 6, '7': 7, '8': 8, '9': 9, '10': 10,
    'J': 11, 'Q': 12, 'K': 13,
}

_thread_local = __import__('threading').local()


def _get_sct():
    if not hasattr(_thread_local, 'sct'):
        _thread_local.sct = mss.mss()
    return _thread_local.sct


def capture_region(region):
    sct = _get_sct()
    monitor = {
        'left': region['x'],
        'top': region['y'],
        'width': region['w'],
        'height': region['h'],
    }
    shot = sct.grab(monitor)
    return Image.frombytes('RGB', shot.size, shot.bgra, 'raw', 'BGRX')


def _preprocess(img):
    img = img.convert('L')
    img = img.resize((img.width * 3, img.height * 3), Image.LANCZOS)
    img = ImageEnhance.Contrast(img).enhance(2.5)
    img = img.point(lambda p: 0 if p < 140 else 255, '1')
    return img


def ocr_value(img):
    processed = _preprocess(img)
    config = r'--psm 8 -c tessedit_char_whitelist=AJQKajqk0123456789'
    raw = pytesseract.image_to_string(processed, config=config).strip().upper()
    raw = re.sub(r'[^A-Z0-9]', '', raw)

    if '10' in raw:
        return 10
    for key, val in CARD_MAP.items():
        if key in raw:
            return val
    return None


def get_card_value(region):
    return ocr_value(capture_region(region))
