"""Cut the showroom products out of the Facebook flyers as transparent images.

Run from the project root:  python tools/cutout_photos.py   (needs opencv-python)
Each outline is in pixels of the original. The edge is refined automatically
within a few pixels of the outline.
"""
import cv2
import numpy as np
from PIL import Image


def load(name):
    return np.array(Image.open(f"images/source/{name}.jpg").convert("RGB"))


def fill(shape, *outlines):
    mask = np.zeros(shape[:2], np.uint8)
    for outline in outlines:
        cv2.fillPoly(mask, [np.array(outline, np.int32)], 255)
    return mask


def refine(img, mask, band=7):
    """Let GrabCut decide only the pixels close to the outline."""
    x, y, w, h = cv2.boundingRect(mask)
    pad = 4 * band
    area = np.s_[max(y - pad, 0):y + h + pad, max(x - pad, 0):x + w + pad]
    full, img, mask = np.zeros_like(mask), img[area], mask[area]
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * band + 1,) * 2)
    gc = np.full(mask.shape, cv2.GC_BGD, np.uint8)
    gc[cv2.dilate(mask, k) > 0] = cv2.GC_PR_BGD
    gc[mask > 0] = cv2.GC_PR_FGD
    gc[cv2.erode(mask, k) > 0] = cv2.GC_FGD
    cv2.grabCut(img[:, :, ::-1].copy(), gc, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    out = np.where((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    out = cv2.morphologyEx(out, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    full[area] = cv2.morphologyEx(out, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    return full


def save(name, img, mask, blur=0.9):
    soft = cv2.GaussianBlur(cv2.erode(mask, np.ones((3, 3), np.uint8)), (0, 0), blur)
    im = Image.fromarray(np.dstack([img, soft]))
    im = im.crop(Image.fromarray(np.where(soft > 40, 255, 0).astype(np.uint8)).getbbox())
    im.save(f"images/cutout-{name}.webp", quality=88, method=6)
    print(name, im.size)


def sofa():
    img = load("recliner")
    body = [(101, 388), (145, 383), (141, 353), (168, 338), (369, 345), (534, 341), (552, 333), (646, 329), (800, 332),
            (814, 353), (835, 359), (847, 465), (882, 457), (994, 469), (1020, 489), (1024, 536), (1171, 562),
            (1177, 595), (1165, 707), (1142, 727), (1128, 725), (1057, 728), (1031, 740), (1031, 797), (1006, 797),
            (1010, 747), (845, 782), (725, 784), (704, 793), (584, 766), (585, 797), (568, 797), (572, 760), (546, 731), (593, 707), (375, 748), (304, 778),
            (239, 781), (104, 713)]
    save("sofa", img, refine(img, fill(img.shape, body)))


def bed():
    img = load("bed")
    body = [(239, 114), (699, 116), (699, 339), (894, 439), (896, 548), (896, 637), (883, 657), (846, 659), (841, 641),
            (322, 670), (320, 694), (285, 692), (281, 670), (274, 648), (270, 579), (261, 544), (248, 456), (245, 352),
            (239, 343)]
    save("bed", img, fill(img.shape, body))


def tv_stand():
    img = load("tv-stand-casablanca")
    body = [(203, 501), (256, 494), (737, 511), (737, 684), (701, 700), (203, 665)]
    save("tv-stand", img, fill(img.shape, body))


def outdoor():
    img = load("outdoor")
    region = [(172, 246), (239, 243), (266, 179), (368, 177), (386, 224), (462, 230), (546, 224), (552, 179),
              (643, 179), (661, 212), (655, 261), (700, 252), (724, 255), (724, 297), (691, 381), (706, 520),
              (612, 562), (293, 559), (208, 520), (217, 381)]
    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB)
    mask = np.where((lab[:, :, 2] > 142) & (lab[:, :, 1] > 122), 255, 0).astype(np.uint8)  # the gold frame against a grey floor
    cv2.ellipse(mask, (462, 279), (130, 47), 2, 0, 360, 255, -1)  # table top
    mask &= fill(img.shape, region)
    _, labels, stats, _ = cv2.connectedComponentsWithStats(mask)
    for i, stat in enumerate(stats):
        if stat[cv2.CC_STAT_AREA] < 250:
            mask[labels == i] = 0
    save("outdoor", img, mask, 0.6)


def cooker():
    img = load("cooker").copy()
    img[726:874, 868:903] = img[726:874, 904:905]  # price tag covering the plain side panel
    body = [(879, 376), (1164, 376), (1165, 517), (1175, 571), (1175, 1012), (1166, 1028), (1153, 1028), (1153, 1016),
            (901, 1016), (901, 1028), (887, 1028), (887, 1015), (874, 1012), (870, 590), (879, 519)]
    save("cooker", img, fill(img.shape, body))


def fridges():
    img = load("fridges")
    boxes = [[(a, 563), (b, 563), (b, 939), (a, 939)] for a, b in ((556, 697), (724, 869), (897, 1046))]
    save("fridges", img, fill(img.shape, *boxes))


def air_fryer():
    img = load("small-appliances")
    body = [(1044, 289), (1065, 285), (1206, 285), (1229, 290), (1230, 305), (1236, 526), (1224, 547), (1211, 558),
            (1192, 560), (1183, 557), (1078, 557), (1058, 556), (1044, 547), (1033, 528), (1040, 414), (1043, 305)]
    save("air-fryer", img, refine(img, fill(img.shape, body), 4))


def slushy():
    img = load("slushy")
    zoomed = [(72, 130), (170, 130), (245, 45), (365, 40), (420, 105), (418, 130), (432, 130), (470, 45), (570, 45),
              (612, 95), (625, 130), (635, 90), (680, 60), (770, 62), (825, 130), (880, 128), (912, 150), (905, 200),
              (897, 245), (895, 290), (860, 295), (850, 400), (850, 570), (832, 575), (832, 640), (855, 690),
              (850, 730), (828, 725), (826, 830), (803, 855), (780, 855), (780, 822), (752, 822), (752, 862),
              (530, 862), (527, 850), (505, 960), (540, 985), (545, 1012), (60, 1008), (25, 970), (40, 925),
              (75, 915), (50, 800), (40, 780), (50, 730), (105, 705), (105, 660), (120, 660), (130, 710), (185, 720),
              (180, 620), (162, 560), (175, 520), (165, 430), (130, 270), (112, 250), (85, 235)]
    body = [(x / 1.1706, 250 + y / 1.1706) for x, y in zoomed]
    save("slushy", img, refine(img, fill(img.shape, body), 5))


def fridge_models():
    img = load("fridges")
    columns = {"h225tts": (22, 179), "h310bit": (207, 358), "h370bit": (385, 525), "h370bit-wd": (556, 697),
               "h370bmib-wd": (724, 869), "h450bit-wd": (897, 1046), "h450bmib-wd": (1077, 1222)}
    for model, (a, b) in columns.items():
        save(model, img, fill(img.shape, [(a, 564), (b, 564), (b, 939), (a, 939)]))


def mirror(img, rows, cols, axis):
    """Rebuild a corner hidden by a price tag from the other side of a symmetrical product."""
    for x in range(*cols):
        img[rows[0]:rows[1], x] = img[rows[0]:rows[1], axis - x]


def small_appliances():
    img = load("small-appliances").copy()
    mirror(img, (565, 592), (214, 262), 593)
    outlines = {
        "mzbl1a": [(269, 246), (270, 238), (320, 238), (321, 246), (327, 250), (363, 255), (367, 259), (362, 282),
            (393, 286), (401, 302), (401, 371), (386, 390), (359, 402), (352, 402), (347, 433),
            (347, 466), (363, 482), (377, 557), (377, 571), (357, 589), (236, 589), (217, 571),
            (217, 557), (226, 492), (239, 469), (242, 436), (246, 430), (232, 302), (232, 282),
            (218, 266), (219, 261), (239, 253)],
        "mzsg1d": [(675, 268), (739, 267), (739, 284), (768, 286), (771, 270), (788, 270), (817, 282), (838, 307),
            (839, 343), (837, 384), (824, 472), (817, 477), (817, 508), (806, 524), (775, 547),
            (768, 566), (757, 566), (755, 558), (703, 566), (646, 564), (569, 543), (563, 534),
            (564, 508), (577, 493), (646, 449), (644, 436), (653, 342), (655, 307), (662, 281)],
        "mzsg2d": [(245, 826), (264, 828), (349, 850), (364, 868), (366, 908), (358, 923), (320, 970), (310, 974),
            (252, 970), (172, 953), (157, 941), (150, 917), (154, 889), (198, 844), (206, 834)],
        "mzbl1c": [(565, 694), (565, 686), (601, 686), (603, 695), (647, 700), (649, 710), (669, 713), (679, 727),
            (677, 795), (662, 816), (643, 819), (633, 821), (632, 853), (650, 877), (652, 950),
            (649, 969), (638, 980), (628, 985), (560, 980), (531, 967), (527, 955), (527, 887),
            (546, 855), (550, 850), (538, 724), (533, 717), (525, 707), (541, 700)],
        "mzsg3d": [(845, 731), (856, 725), (887, 725), (887, 738), (910, 738), (910, 729), (919, 728), (942, 737),
            (957, 753), (958, 784), (953, 843), (947, 893), (942, 895), (942, 916), (935, 934),
            (926, 939), (897, 963), (851, 974), (806, 974), (736, 954), (730, 943), (731, 929),
            (743, 918), (820, 877), (817, 866), (827, 771), (829, 757), (836, 741)],
        "mzbl1b": [(1149, 695), (1150, 686), (1188, 686), (1189, 695), (1222, 702), (1222, 710), (1217, 724), (1236, 726),
            (1247, 739), (1246, 795), (1231, 819), (1211, 823), (1207, 848), (1208, 872), (1224, 892),
            (1228, 947), (1219, 957), (1210, 964), (1132, 964), (1115, 952), (1113, 940), (1117, 887),
            (1130, 870), (1130, 848), (1127, 804), (1119, 727), (1120, 717), (1111, 707), (1117, 702)],
    }
    handles = {"mzsg1d": ((748, 304), (54, 17)), "mzsg3d": ((895, 757), (39, 13))}
    for model, body in outlines.items():
        mask = fill(img.shape, body)
        if model in handles:
            cv2.ellipse(mask, *handles[model], 0, 0, 360, 0, -1)
        save(model, img, refine(img, mask, 3))


def sharp_aircon():
    img = load("aircon")
    body = [(40, 362), (72, 316), (78, 306), (100, 306), (505, 374), (512, 387), (512, 469), (506, 482), (485, 494),
            (468, 486), (126, 435), (79, 480), (39, 480)]
    save("sharp-aircon", img, fill(img.shape, body))


def cooker_dss556():
    img = load("cooker").copy()
    mirror(img, (684, 876), (262, 334), 827)
    body = [(271, 378), (278, 375), (544, 375), (552, 381), (553, 522), (561, 586), (563, 1009), (553, 1011),
            (553, 1024), (534, 1024), (534, 1011), (296, 1011), (296, 1024), (278, 1024), (278, 1011),
            (266, 1009), (266, 586), (271, 522)]
    save("dss556", img, fill(img.shape, body))


def marrakesh():
    img = load("tv-stand").copy()
    img[1043:1058, 945:1138] = img[1042:1043, 945:1138]  # caption covering the plain base
    body = [(864, 926), (1185, 924), (1205, 934), (1205, 1034), (1198, 1036), (1198, 1044), (951, 1055),
            (872, 1057), (872, 1049), (864, 1046)]
    save("marrakesh", img, fill(img.shape, body))


if __name__ == "__main__":
    for make in (sofa, bed, tv_stand, outdoor, cooker, fridges, air_fryer, slushy,
                 fridge_models, small_appliances, sharp_aircon, cooker_dss556, marrakesh):
        make()
