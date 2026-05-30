"""Run this to measure how long one capture+OCR cycle takes."""
import time
from capture import capture_region, ocr_value, _preprocess, capture_region

REGION = {'x': 400, 'y': 300, 'w': 220, 'h': 160}  # adjust to your card area
RUNS = 20

# warm up
img = capture_region(REGION)

grab_times = []
ocr_times = []

for _ in range(RUNS):
    t0 = time.perf_counter()
    img = capture_region(REGION)
    t1 = time.perf_counter()
    ocr_value(img)
    t2 = time.perf_counter()

    grab_times.append((t1 - t0) * 1000)
    ocr_times.append((t2 - t1) * 1000)

total = [g + o for g, o in zip(grab_times, ocr_times)]

print(f"{'':=<40}")
print(f"  Grab      avg {sum(grab_times)/RUNS:6.1f} ms   max {max(grab_times):6.1f} ms")
print(f"  OCR       avg {sum(ocr_times)/RUNS:6.1f} ms   max {max(ocr_times):6.1f} ms")
print(f"  Total     avg {sum(total)/RUNS:6.1f} ms   max {max(total):6.1f} ms")
print(f"{'':=<40}")
print(f"  Max real poll rate: ~{1000//(sum(total)/RUNS):.0f} captures/sec")
