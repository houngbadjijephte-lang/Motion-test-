"""Cut the 3D Engine Bag out of the tour poster crop (pcrop = poster[560:1680, 480:1740]).
The poster ground is exactly grey 176: ground = that grey, connected to the outside of a loose polygon
(which keeps the cast shadow and the poster text out) or forming the handle holes. Everything else inside
the polygon is the bag. The flat cast shadow (grey 141) touching the outside is ground too. The outline is smoothed (more along the bottom), pulled in 1 px and
softened; the bottom fades out over its last 90 px instead of ending on the shadow.
usage: postercut2.py pcrop.png out.png overlay.png"""
import sys, cv2, numpy as np
src, out, ovp = sys.argv[1:4]
img = cv2.imread(src); h, w = img.shape[:2]
g = img.astype(np.int16)
poly = np.array([(330, 300), (420, 60), (560, 18), (700, 60), (760, 40), (880, 58), (965, 200), (1010, 330),
                 (1180, 450), (1250, 600), (1250, 800), (1150, 1000), (950, 1100), (500, 1112), (230, 1092),
                 (100, 1025), (66, 900), (75, 700), (120, 540), (190, 420), (300, 370)], np.int32)
inside = np.zeros((h, w), np.uint8); cv2.fillPoly(inside, [poly], 1)
ground = (np.abs(g - 176).max(axis=2) <= 2) & (np.ptp(g, axis=2) <= 2)
# the cast shadow is flat too (grey 141): ground when it connects to the outside
shadow = (np.abs(g - 141).max(axis=2) <= 1) & (np.ptp(g, axis=2) <= 1)
ns, slab, sst, _ = cv2.connectedComponentsWithStats(shadow.astype(np.uint8), connectivity=4)
n, lab, st, _ = cv2.connectedComponentsWithStats(ground.astype(np.uint8), connectivity=4)
outside = cv2.dilate(1 - inside, np.ones((3, 3), np.uint8)) > 0
bg = np.zeros((h, w), bool)
for i in range(1, n):
    comp = lab == i
    hole = st[i, cv2.CC_STAT_AREA] > 1500 and st[i, cv2.CC_STAT_TOP] < 250  # the handle loops only
    if outside[comp].any() or hole:
        bg |= comp
for i in range(1, ns):
    comp = slab == i
    if outside[comp].any() and sst[i, cv2.CC_STAT_AREA] > 200:
        bg |= comp
m = ((inside > 0) & ~bg).astype(np.uint8) * 255
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
# the soft line between the cast shadow and the ground, under the left of the lip: thin, so a wider opening there removes it
low = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((11, 11), np.uint8)); m[900:, :360] = low[900:, :360]
n, lab, st, _ = cv2.connectedComponentsWithStats(m)
m = np.where(lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]), 255, 0).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
# a smooth outline: the threshold edge is bumpy (jpeg noise), so blur the mask and cut it again at half,
# much more along the bottom, where the bag meets its shadow
sm = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.0)
sb = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 6.0)
wb = np.clip((np.arange(h)[:, None] - 860) / 60, 0, 1) * np.ones((1, w))
m = np.where((1 - wb) * sm + wb * sb >= 127.5, 255, 0).astype(np.uint8)
m = cv2.erode(m, np.ones((3, 3), np.uint8))
a = cv2.GaussianBlur(m, (0, 0), 0.9).astype(np.float32)
# the bottom, where the bag meets its shadow on the poster (grey contact shadow, a lit band of ground): it fades into
# the dark over its last 90 px instead of ending on a cut; laid on the poster, the poster's own bag shows through there
yy = np.arange(h, dtype=np.float32)[:, None]
fade = np.clip((1069 - yy) / 90.0, 0, 1)  # crop rows 979 -> 1069, the last 90 px of the bag
fade = fade * fade * (3 - 2 * fade)
a = a * fade
a = np.clip(a, 0, 255).astype(np.uint8)
ov = img.copy(); ov[a < 128] = (ov[a < 128] * 0.4 + np.array([0, 0, 255]) * 0.6).astype(np.uint8)
cv2.polylines(ov, [poly], True, (0, 255, 0), 2); cv2.imwrite(ovp, ov)
rgba = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA); rgba[:, :, 3] = a
ys, xs = np.where(a > 8)
print('bbox in crop', xs.min(), ys.min(), xs.max(), ys.max())
# the box of the first cut (1122 x 1035 from (79, 39)), kept so every placement in the film stays valid
X0, Y0, X1, Y1 = 79, 39, 1200, 1073
assert xs.min() >= X0 and ys.min() >= Y0 and xs.max() <= X1 and ys.max() <= Y1
cv2.imwrite(out, rgba[Y0:Y1 + 1, X0:X1 + 1])
