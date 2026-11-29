"""Assemble the Act 6 painted poses and export the review animation."""

from pathlib import Path
import runpy

import cv2
import numpy as np
from PIL import Image, ImageChops, ImageFilter

ROOT = Path(__file__).resolve().parent
PREVIOUS = runpy.run_path(str(ROOT.parent / "phase6.1" / "build.py"))
SIZE = PREVIOUS["SIZE"]
COUNT = PREVIOUS["COUNT"]
FPS = PREVIOUS["FPS"]
display = PREVIOUS["display"]
polygon = PREVIOUS["polygon"]
load_rgb = PREVIOUS["load_rgb"]
assert_fixed = PREVIOUS["assert_fixed"]

LEFT, TOP, RIGHT, BOTTOM = PREVIOUS["REFERENCE"]
CROP_SIZE = (RIGHT - LEFT, BOTTOM - TOP)
X, Y = np.meshgrid(np.arange(CROP_SIZE[0], dtype=np.float32),
                   np.arange(CROP_SIZE[1], dtype=np.float32))

# Original cap, ears and face outline in the ImageGen crop. The lower edge
# runs through the torso, where the motion falls off before the fixed props.
HEAD = ((36, 214), (56, 201), (82, 183), (79, 161), (81, 148),
        (87, 136), (95, 125), (106, 119), (121, 113), (138, 113),
        (143, 101), (151, 91), (165, 81), (183, 70), (204, 61),
        (216, 60), (219, 53), (230, 47), (243, 45), (251, 49),
        (255, 52), (274, 50), (302, 52), (318, 59), (329, 73),
        (338, 92), (345, 109), (355, 101), (365, 93), (378, 87),
        (395, 86), (411, 90), (425, 104), (433, 118), (437, 141),
        (432, 159), (431, 172), (443, 177), (453, 187), (467, 196),
        (479, 210), (492, 226), (508, 247), (517, 268), (521, 292),
        (518, 318), (505, 342), (491, 362), (464, 387), (410, 411),
        (359, 439), (275, 460), (170, 465), (66, 455), (61, 386),
        (59, 350), (42, 328), (38, 277))

FACE = ((158, 263), (168, 237), (200, 218), (258, 210), (318, 196),
        (355, 187), (397, 188), (416, 212), (420, 263), (415, 293),
        (382, 318), (350, 343), (278, 352), (234, 335), (180, 312))
PAW = ((265, 417), (274, 386), (288, 362), (310, 345), (348, 340),
       (369, 359), (364, 391), (346, 437), (301, 449), (271, 442))
ART = ((550, 112), (657, 108), (657, 250), (549, 250))
DNA_AND_PLANT = ((669, 0), (893, 0), (893, 546), (782, 546),
                 (767, 504), (775, 448), (748, 435), (751, 409),
                 (732, 409), (702, 381), (674, 356), (669, 340))
TITLE = ((0, 0), (689, 0), (688, 112), (521, 112), (517, 174), (0, 174))

# Native head translation and pitch, plus the measured donor nose coordinates
# after normalizing the ImageGen crop. All temporal in-betweens use the same
# cap and ear drawing with an interpolated rigid transform.
POSES = {
    "focus_in": (2, 2, 0.35, (337, 292)),
    "focus": (4, 5, 0.65, (338, 290)),
    "focus_turn": (4, 7, 0.8, (338, 290)),
    "lift_in_1": (-6, -7, -0.45, (307, 271)),
    "lift_in_2": (-11, -10, -0.65, (277, 250)),
    "eureka": (-15, -13, -0.8, (283, 257)),
    "eureka_nod_in": (-15, -12, -0.6, (283, 258)),
    "eureka_smile": (-15, -11, -0.35, (275, 250)),
    "eureka_proud": (-14, -11, -0.45, (278, 252)),
    "eureka_proud_breathe": (-14, -14, -0.55, (278, 240)),
}
# Each entry is an exact cel. In-betweens are placed at the edges of holds.
TRACK = ((0, "original"), (10, "focus_in"), (13, "focus"),
         (24, "focus_turn"), (36, "focus"), (42, "focus_in"),
         (45, "original"), (48, "lift_in_1"), (51, "lift_in_2"),
         (54, "eureka"), (69, "eureka_nod_in"), (72, "eureka_smile"),
         (81, "eureka_nod_in"), (84, "eureka_proud"),
         (101, "eureka_proud_breathe"), (119, "eureka_proud"))
MOMENTS = {index: name for index, name in TRACK
           if index in (0, 10, 13, 24, 48, 51, 54, 69, 72, 84, 101)}
MOMENTS[134] = "end-proud"
NEAR_SCOPE = ("focus_in", "focus", "focus_turn", "lift_in_1")
PAW_OFFSETS = {"focus_in": (0, 3), "focus": (-11, 15), "focus_turn": (-15, 15)}


def crop_mask(points, expand=0, blur=0):
    outline = polygon([(x + LEFT, y + TOP) for x, y in points])
    if expand:
        outline = outline.filter(ImageFilter.MaxFilter(2 * expand + 1))
    if blur:
        outline = outline.filter(ImageFilter.GaussianBlur(blur))
    return np.asarray(outline.crop(PREVIOUS["REFERENCE"]))


EYEPIECE_CONTACT = crop_mask(((344, 249), (352, 244), (368, 250),
                             (391, 266), (406, 293), (395, 310),
                             (365, 296), (343, 278)), blur=3.8)


def masks():
    protected = Image.new("L", SIZE)
    for contour in (TITLE, ART, DNA_AND_PLANT, *(PREVIOUS[key] for key in (
            "MICROSCOPE", "LEFT_STACK", "TUBES_AND_RACK", "CANDLE",
            "RIGHT_GLASS", "CULTURE_DISH"))):
        protected = ImageChops.lighter(protected, polygon(contour))
    union = Image.new("L", SIZE)
    # The union covers the original and the extremes of the whole head.
    for dx, dy in ((0, 0), (7, 9), (-23, -25)):
        shifted = [(x + LEFT + dx, y + TOP + dy) for x, y in HEAD]
        union = ImageChops.lighter(union, polygon(shifted))
    clearance = union.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(2.5))
    scope = polygon(PREVIOUS["MICROSCOPE"]).filter(ImageFilter.MaxFilter(3))
    scope_edge = scope.filter(ImageFilter.GaussianBlur(1.1))
    soft_protection = ImageChops.lighter(protected, scope_edge)
    matte = ImageChops.multiply(clearance, ImageChops.invert(soft_protection))
    return matte.crop(PREVIOUS["REFERENCE"]), protected


def remap(data, dx, dy):
    return cv2.remap(data, X - dx, Y - dy, cv2.INTER_LINEAR,
                     borderMode=cv2.BORDER_REPLICATE)


def blend(front, back, matte):
    return np.asarray(Image.composite(Image.fromarray(front), Image.fromarray(back),
                                      Image.fromarray(matte)))


def rigid_map(dx, dy, degrees):
    # The cap, ears and forehead lie in the full-weight zone. The falloff
    # below the cheek softens the join into the original stationary torso.
    t = np.clip((Y - 335) / 114, 0, 1)
    weight = 1 - t * t * (3 - 2 * t)
    angle = np.deg2rad(degrees * weight)
    x = X - 281 - dx * weight
    y = Y - 168 - dy * weight
    src_x = 281 + x * np.cos(angle) + y * np.sin(angle)
    src_y = 168 - x * np.sin(angle) + y * np.cos(angle)
    return src_x.astype(np.float32), src_y.astype(np.float32)


def motion_cel(data, mapping):
    return cv2.remap(data, *mapping, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def scope_free_face(p0):
    scope = polygon(PREVIOUS["MICROSCOPE"]).crop(PREVIOUS["REFERENCE"])
    # Old occluded pixels behind the eyepiece sit under the painted far eye.
    scope = np.asarray(scope.filter(ImageFilter.MaxFilter(7))).copy()
    scope[Y > 377] = 0
    return cv2.inpaint(p0, scope, 5, cv2.INPAINT_TELEA)


def painted_cel(name, p0, face_base):
    dx, dy, angle, (nose_x, nose_y) = POSES[name]
    donor = np.asarray(load_rgb(ROOT / "source" / f"{name}.png").resize(
        CROP_SIZE, Image.Resampling.LANCZOS))
    shift_x, shift_y = 327 - nose_x, 282 - nose_y
    if name in ("lift_in_2", *tuple(POSES)[5:]):
        shift_x -= 5
        shift_y -= 9
    aligned = remap(donor, shift_x, shift_y)
    decorate = crop_mask(FACE, blur=8).copy()
    # Leave donor scope pigment outside the moving artwork. The fixed original
    # scope is restored separately in the final composite.
    donor_scope = polygon(PREVIOUS["MICROSCOPE"]).crop(PREVIOUS["REFERENCE"])
    occlusion = remap(np.asarray(donor_scope.filter(ImageFilter.MaxFilter(13))),
                      shift_x, shift_y)
    decorate = cv2.multiply(decorate, 255 - cv2.GaussianBlur(occlusion, (0, 0), 3),
                            scale=1 / 255)
    face = blend(aligned, face_base, decorate)
    paw = p0
    if name in PAW_OFFSETS:
        x, y = PAW_OFFSETS[name]
        paw_plate = remap(donor, x, y)
        digit = crop_mask(((276, 409), (283, 386), (300, 375), (326, 364),
                           (343, 366), (349, 382), (349, 395), (328, 401),
                           (303, 405), (283, 422)), blur=5)
        paw = blend(paw_plate, p0, digit)
    return (dx, dy, angle, float(name in NEAR_SCOPE)), face, paw


def interpolate(first, second, progress):
    return tuple(a + (b - a) * progress for a, b in zip(first, second, strict=True))


def dissolve(first, second, progress):
    return cv2.addWeighted(first, 1 - progress, second, progress, 0)


def flow_between(first, second):
    region = np.s_[185:365, 145:430]
    gray = [cv2.cvtColor(image[region], cv2.COLOR_RGB2GRAY) for image in (first, second)]
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    flows = []
    for a, b in (gray, gray[::-1]):
        flow = np.zeros((*X.shape, 2), dtype=np.float32)
        flow[region] = dis.calc(a, b, None)
        flows.append(flow)
    return flows


def tween(first, second, progress, flows):
    pose_a, face_a, paw_a = first
    pose_b, face_b, paw_b = second
    eased = progress * progress * (3 - 2 * progress)
    forward, backward = flows
    a = remap(face_a, forward[:, :, 0] * eased, forward[:, :, 1] * eased)
    b = remap(face_b, backward[:, :, 0] * (1 - eased), backward[:, :, 1] * (1 - eased))
    return interpolate(pose_a, pose_b, eased), dissolve(a, b, eased), dissolve(paw_a, paw_b, eased)


def render(cel, p0, original, backing, head_matte, matte, fixed_display, base_display):
    (dx, dy, angle, contact), face, paw = cel
    mapping = rigid_map(dx, dy, angle)
    moving = motion_cel(face, mapping)
    moved_matte = motion_cel(head_matte, mapping)
    actor = blend(moving, backing, moved_matte)
    # The original forepaw is stationary through discovery. In the three
    # focusing cels the donor only substitutes the paint around the fingers.
    actor = blend(paw, actor, crop_mask(PAW, blur=3))
    if contact:
        nearby = cv2.multiply(EYEPIECE_CONTACT, contact)
        actor = blend(original, actor, nearby)
    insert = blend(actor, original, np.asarray(matte))
    native = p0.copy()
    native.paste(Image.fromarray(insert), (LEFT, TOP))
    shown = Image.composite(base_display, display(native), fixed_display)
    return native, shown


def head_layers(original):
    outline = crop_mask(HEAD)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))
    inside = cv2.erode(outline, kernel) > 0
    outside = cv2.dilate(outline, kernel) == 0
    labels = np.where(outline > 0, cv2.GC_PR_FGD, cv2.GC_PR_BGD).astype(np.uint8)
    labels[inside] = cv2.GC_FGD
    labels[outside] = cv2.GC_BGD
    models = [np.zeros((1, 65), np.float64) for _ in range(2)]
    cv2.grabCut(original.copy(), labels, None, *models, 3, cv2.GC_INIT_WITH_MASK)
    measured = ((labels & 1) * 255).astype(np.uint8)
    # Use the painted contour above the cheeks, and the traced, hidden contour
    # through the torso where the motion already tapers off.
    measured[Y > 363] = outline[Y > 363]
    matte = cv2.GaussianBlur(measured, (0, 0), 0.7)
    extent = cv2.dilate(measured, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    clean = cv2.inpaint(original, extent, 6, cv2.INPAINT_TELEA)
    donor = np.asarray(load_rgb(ROOT / "source" / "lift_in_2.png").resize(
        CROP_SIZE, Image.Resampling.LANCZOS))
    wall = crop_mask(((442, 155), (568, 155), (568, 337), (535, 370),
                      (482, 367), (461, 331), (453, 270)), blur=5)
    clean = blend(donor, clean, wall)
    backing = blend(clean, original, cv2.GaussianBlur(extent, (0, 0), 0.8))
    return matte, backing


def main():
    p0 = load_rgb(PREVIOUS["STORYBOARD"]).crop(PREVIOUS["CROP"])
    original = np.asarray(p0.crop(PREVIOUS["REFERENCE"]))
    matte, protected = masks()
    full_matte = Image.new("L", SIZE)
    full_matte.paste(matte, (LEFT, TOP))
    fixed = full_matte.point(lambda value: 0 if value else 255)
    fixed_display = display(fixed, Image.Resampling.NEAREST)
    protected_display = display(protected, Image.Resampling.NEAREST)
    base_display = display(p0)
    head_matte, backing = head_layers(original)
    face_base = scope_free_face(original)
    cels = {"original": ((0, 0, 0, 1), face_base, original)}
    cels.update({name: painted_cel(name, original, face_base) for name in POSES})
    native_dir = ROOT / "keyframes"
    native_dir.mkdir(exist_ok=True)
    frames, moments = [], []
    for (start, name), (end, next_name) in zip(TRACK, (*TRACK[1:], (COUNT, None))):
        length = end - start
        transition = min(4, length - 1) if next_name else 0
        if name in ("eureka_proud", "eureka_proud_breathe") and next_name:
            transition = 10
        elif next_name in ("focus_turn", "eureka_nod_in", "eureka_proud"):
            transition = min(6, length - 1)
        if transition:
            flows = flow_between(cels[name][1], cels[next_name][1])
        for index in range(start, end):
            if index >= end - transition:
                progress = (index - end + transition + 1) / (transition + 1)
                cel = tween(cels[name], cels[next_name], progress, flows)
            else:
                cel = cels[name]
            if name == "original" and cel is cels[name]:
                native, shown = p0, base_display
            else:
                native, shown = render(cel, p0, original, backing, head_matte,
                                       matte, fixed_display, base_display)
            assert_fixed(p0, native, fixed)
            assert_fixed(base_display, shown, fixed_display)
            assert_fixed(base_display, shown, protected_display)
            frames.append(shown)
            if index in MOMENTS:
                label = MOMENTS[index]
                native.save(native_dir / f"{index:03}-{label}.png", optimize=True)
                moments.append((f"{index:03} | {index / FPS:.2f} s | {label}", shown))
    assert len(frames) == COUNT and frames[0].tobytes() == base_display.tobytes()
    assert frames[-1].tobytes() == frames[119].tobytes() != base_display.tobytes()
    # Reuse the prior export and verifier with this phase as the destination.
    for method in ("export", "verify_apng"):
        PREVIOUS[method].__globals__["ROOT"] = ROOT
        PREVIOUS[method](frames)
    PREVIOUS["sheet"](ROOT / "key-moments.jpg", moments)
    print("135 decoded APNG frames match the render at 30 fps, loop=0.")


if __name__ == "__main__":
    main()
