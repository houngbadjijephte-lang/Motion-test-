"""The blade mask of the 3D bag (assets/bag3d/bag-3d.png): white where the fan blades are, feathered, with the cone
and the chrome lip left out, so a rotating copy can spin the blades in place. Writes assets/bag3d/blades-mask.png.
Hub (440, 690), blade spacing about 12.8 deg (28 blades); the scenes rotate by the angle modulo that spacing.
Run: python3 tools/blades.py"""
import pathlib, cv2, numpy as np
root = pathlib.Path(__file__).resolve().parent.parent
bag = cv2.imread(str(root / "assets/bag3d/bag-3d.png"), cv2.IMREAD_UNCHANGED)
h, w = bag.shape[:2]
m = np.zeros((h, w), np.uint8)
blades = np.array([(150, 560), (200, 470), (300, 435), (420, 430), (500, 460), (538, 520), (546, 620), (543, 760),
                   (528, 880), (478, 948), (380, 972), (262, 958), (178, 900), (142, 800), (136, 680)], np.int32)
cv2.fillPoly(m, [blades], 255)
m = cv2.erode(m, np.ones((31, 31), np.uint8))
cv2.ellipse(m, (372, 690), (112, 102), 0, 0, 360, 0, -1)  # the cone stays still
m = cv2.GaussianBlur(m, (0, 0), 12)
out = np.zeros((h, w, 4), np.uint8); out[:, :, :3] = 255; out[:, :, 3] = m
cv2.imwrite(str(root / "assets/bag3d/blades-mask.png"), out)
print("blades-mask.png", w, h)
