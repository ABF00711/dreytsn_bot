import threading
import time
import pyautogui

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0

POLL_INTERVAL = 0.04       # 25fps
STABLE_NEEDED = 2          # consecutive identical reads to confirm a card


class Bot:
    def __init__(self, get_region, on_status=None):
        self._get_region = get_region
        self._on_status = on_status
        self._running = False
        self._thread = None

    def start(self):
        if self._running:
            return
        self._running = True
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def stop(self):
        self._running = False

    # ------------------------------------------------------------------

    def _status(self, msg):
        if self._on_status:
            self._on_status(msg)

    def _click(self):
        region = self._get_region()
        cx = region['x'] + region['w'] // 2
        cy = region['y'] + region['h'] // 2
        pyautogui.click(cx, cy)

    def _loop(self):
        from capture import get_card_value

        before = None      # last confirmed card value
        last_raw = None    # last raw OCR value seen
        stable_count = 0   # how many frames in a row we've seen last_raw

        self._status('Running...')

        while self._running:
            region = self._get_region()
            value = get_card_value(region)

            if value is None:
                time.sleep(POLL_INTERVAL)
                continue

            if value == last_raw:
                stable_count += 1
            else:
                last_raw = value
                stable_count = 1

            if stable_count == STABLE_NEEDED:
                # New card confirmed
                current = value
                label = {1:'A',11:'J',12:'Q',13:'K'}.get(current, str(current))
                self._status(f'Card: {label}  |  Prev: {before}')

                if before is not None and before + current == 13 or current == 13:
                    self._click()
                    prev_label = {1:'A',11:'J',12:'Q',13:'K'}.get(before, str(before))
                    self._status(f'CLICK!  {prev_label} + {label} = 13')

                before = current

            time.sleep(POLL_INTERVAL)

        self._status('Stopped')
