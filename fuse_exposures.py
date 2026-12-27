# Offline exposure fusion helper. Requires: pip install opencv-python
# Usage: python fuse_exposures.py dark.jpg normal.jpg bright.jpg output.jpg
import sys
import cv2

if len(sys.argv) != 5:
    raise SystemExit("Usage: python fuse_exposures.py dark.jpg normal.jpg bright.jpg output.jpg")

images = [cv2.imread(p) for p in sys.argv[1:4]]
if any(img is None for img in images):
    raise SystemExit("Could not read one or more input images")

fusion = cv2.createMergeMertens()
result = fusion.process(images)
result = (result * 255).clip(0, 255).astype("uint8")
if not cv2.imwrite(sys.argv[4], result):
    raise SystemExit("Could not save output image")
print("Saved fused image:", sys.argv[4])
