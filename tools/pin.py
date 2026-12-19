"""Render a Psych Report Templates pin (1000x1500) matching Q's model pin."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2  # supersample
W, H = 1000 * S, 1500 * S
F = "/home/claude/work/fonts/"
BG = (245, 249, 252)
DOT = (214, 226, 232)
DARK = (15, 59, 61)
TEAL = (22, 164, 165)
RED = (242, 42, 66)
RED_D = (196, 26, 48)
BADGE = (53, 199, 222)
TAB = (10, 56, 53)


def font(name, px):
    return ImageFont.truetype(F + name, int(px * S))


def spaced_width(d, text, f, sp):
    w = 0
    for i, ch in enumerate(text):
        w += d.textlength(ch, font=f) + (sp * S if i < len(text) - 1 else 0)
    return w


def draw_spaced(d, xy_center_x, y, text, f, sp, fill, anchor="center", right=None):
    w = spaced_width(d, text, f, sp)
    if right is not None:
        x = right * S - w
    else:
        x = xy_center_x * S - w / 2
    for ch in text:
        d.text((x, y * S), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + sp * S
    return w


def crop_page(path, whole=False):
    """Pull the page (largest white area) out of a screenshot of a preview image."""
    import cv2
    im = Image.open(path).convert("RGB")
    a = np.asarray(im)
    if whole:
        s_ = a.astype(int).sum(axis=2)
        ys, xs = np.where(s_ > 450)
        # stop above a dark footer band
        rows = np.where((s_ > 450).mean(axis=1) > 0.5)[0]
        return im.crop((xs.min(), rows.min(), xs.max() + 1, rows.max() + 1))
    white = (a.min(axis=2) > 246).astype(np.uint8)
    white = cv2.morphologyEx(white, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(white, 8)
    i = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    x, y, w, h = stats[i, :4]
    return im.crop((x, y, x + w, y + h))


def rounded_mask(size, r):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), r, fill=255)
    return m


def device(page, w, h, border, color, radius, yoff=0.0):
    """A tablet-style frame showing part of the page (from yoff down)."""
    w, h, border, radius = w * S, h * S, border * S, radius * S
    dev = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    frame = Image.new("RGBA", (w, h), color + (255,))
    dev.paste(frame, (0, 0), rounded_mask((w, h), radius))
    iw, ih = w - 2 * border, h - 2 * border
    scale = iw / page.width
    pg = page.resize((iw, int(page.height * scale)), Image.LANCZOS)
    inner = Image.new("RGB", (iw, ih), (255, 255, 255))
    if pg.height <= ih:
        inner.paste(pg, (0, (ih - pg.height) // 2))
    else:
        top = int(yoff * pg.height)
        top = max(0, min(top, pg.height - ih))
        inner.paste(pg.crop((0, top, iw, top + ih)), (0, 0))
    dev.paste(inner, (border, border), rounded_mask((iw, ih), max(radius - border, 4)))
    return dev


def paste_with_shadow(canvas, obj, xy, angle, shadow_off=(10, 16), blur=18, alpha=90):
    obj = obj.rotate(angle, resample=Image.BICUBIC, expand=True, fillcolor=(0, 0, 0, 0))
    m = 3 * blur * S
    a = Image.new("L", (obj.width + 2 * m, obj.height + 2 * m), 0)
    a.paste(obj.split()[3].point(lambda v: alpha if v > 8 else 0), (m, m))
    a = a.filter(ImageFilter.GaussianBlur(blur * S))
    sh = Image.new("RGBA", a.size, (0, 0, 0, 0))
    sh.putalpha(a)
    x, y = int(xy[0] * S), int(xy[1] * S)
    canvas.alpha_composite(sh, (x + shadow_off[0] * S - m, y + shadow_off[1] * S - m))
    canvas.alpha_composite(obj, (x, y))


def logo(d, x, y):
    f1 = font("DMSerifDisplay-Regular.ttf", 30)
    f2 = font("Poppins-ExtraBold.ttf", 34)
    cx = x + 98
    draw_spaced(d, cx, y, "PSYCH", f1, 2, TEAL)
    # red pill
    d.rounded_rectangle(((x + 8) * S, (y + 40) * S, (x + 188) * S, (y + 86) * S), 14 * S, fill=RED)
    draw_spaced(d, cx, y + 39, "REPORT", f2, 1, (255, 255, 255))
    draw_spaced(d, cx, y + 88, "TEMPLATES", f1, 1, TEAL)
    # check badge
    bx, by, r = x + 190, y + 40, 14
    d.ellipse(((bx - r) * S, (by - r) * S, (bx + r) * S, (by + r) * S), fill=BADGE, outline=(255, 255, 255), width=3 * S)
    d.line([((bx - 6) * S, by * S), ((bx - 1) * S, (by + 5) * S), ((bx + 7) * S, (by - 5) * S)], fill=(255, 255, 255), width=4 * S, joint="curve")


def arrow(d):
    # curved red arrow from the left side down into the button
    pts = []
    x0, y0 = 95, 1085
    for i in range(41):
        t = i / 40
        # quadratic bezier: start, control, end
        cx, cy = 70, 1330
        ex, ey = 205, 1355
        px = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * ex
        py = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * ey
        pts.append((px * S, py * S))
    d.line(pts, fill=RED, width=11 * S, joint="curve")
    r = 5.5 * S
    d.ellipse((pts[0][0] - r, pts[0][1] - r, pts[0][0] + r, pts[0][1] + r), fill=RED)
    # arrowhead
    ex, ey = 222, 1357
    d.polygon([(ex * S, ey * S), ((ex - 34) * S, (ey - 26) * S), ((ex - 28) * S, (ey + 22) * S)], fill=RED)


def fit_font(d, text, name, max_w, max_px, sp=0):
    px = max_px
    while px > 40:
        f = font(name, px)
        if spaced_width(d, text, f, sp) <= max_w * S:
            return f, px
        px -= 4
    return font(name, px), px


def render(spec, page1, page2, out, yoff2=0.0):
    """spec: dict with kicker, big, serif, band, topright."""
    im = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(im)
    step = 22 * S
    r = 1.6 * S
    for yy in range(step // 2, H, step):
        for xx in range(step // 2, W, step):
            d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=DOT)

    logo(d, 40, 34)
    draw_spaced(d, 0, 64, spec.get("topright", "EDITABLE WORD"), font("Poppins-Bold.ttf", 21), 4, TEAL, right=960)

    # kicker
    kick = spec.get("kicker", "EDITABLE")
    fk, _ = fit_font(d, kick, "Poppins-ExtraBold.ttf", 860, 34, sp=12)
    draw_spaced(d, 500, 168, kick, fk, 12, TEAL)

    # big name (Anton, dark teal), auto-fit
    big = spec["big"]
    f, px = fit_font(d, big, "Anton-Regular.ttf", 880, 230, sp=2)
    bb = d.textbbox((0, 0), big, font=f)
    w = spaced_width(d, big, f, 2)
    top_target = 222 * S
    cap_h = bb[3] - bb[1]
    box_h = 200 * S
    y = top_target + (box_h - cap_h) / 2 - bb[1]
    x = 500 * S - w / 2
    for ch in big:
        d.text((x, y), ch, font=f, fill=DARK)
        x += d.textlength(ch, font=f) + 2 * S

    # serif line
    serif = spec.get("serif", "Report Template")
    fs, _ = fit_font(d, serif, "DMSerifDisplay-Regular.ttf", 900, 96)
    sb = d.textbbox((0, 0), serif, font=fs)
    d.text((500 * S - (sb[2] - sb[0]) / 2 - sb[0], 432 * S - sb[1]), serif, font=fs, fill=TEAL)

    # band
    band = spec.get("band")
    if band:
        fb, _ = fit_font(d, band, "Poppins-Bold.ttf", 760, 34, sp=6)
        bw = spaced_width(d, band, fb, 6)
        pad = 36 * S
        x0 = 500 * S - bw / 2 - pad
        x1 = 500 * S + bw / 2 + pad
        d.rectangle((x0, 530 * S, x1, 596 * S), fill=TEAL)
        tb = d.textbbox((0, 0), "A", font=fb)
        ty = 563 * S - (tb[1] + tb[3]) / 2
        xx = 500 * S - bw / 2
        for ch in band:
            d.text((xx, ty), ch, font=fb, fill=(255, 255, 255))
            xx += d.textlength(ch, font=fb) + 6 * S

    # devices
    big_dev = device(page1, 640, 600, 14, (42, 168, 170), 22)
    paste_with_shadow(im, big_dev, (128, 628), 3.2)
    tab = device(page2, 420, 300, 13, TAB, 22, yoff=yoff2)
    paste_with_shadow(im, tab, (532, 945), -3.6)

    d = ImageDraw.Draw(im)
    arrow(d)

    # button
    bx0, by0, bx1, by1 = 232, 1318, 768, 1414
    d.rounded_rectangle((bx0 * S, (by0 + 10) * S, bx1 * S, (by1 + 10) * S), 48 * S, fill=RED_D)
    d.rounded_rectangle((bx0 * S, by0 * S, bx1 * S, by1 * S), 48 * S, fill=RED)
    fbtn = font("Poppins-ExtraBold.ttf", 52)
    label = spec.get("button", "DOWNLOAD")
    aw = 58 * S  # drawn arrow width incl. gap
    bw = spaced_width(d, label, fbtn, 5) + aw
    tb = d.textbbox((0, 0), "D", font=fbtn)
    ty = (by0 + by1) / 2 * S - (tb[1] + tb[3]) / 2
    xx = (bx0 + bx1) / 2 * S - bw / 2
    for ch in label:
        d.text((xx, ty), ch, font=fbtn, fill=(255, 255, 255))
        xx += d.textlength(ch, font=fbtn) + 5 * S
    # drawn arrow
    cy = (by0 + by1) / 2 * S
    ax0 = xx + 14 * S
    ax1 = ax0 + 40 * S
    d.line([(ax0, cy), (ax1 - 6 * S, cy)], fill=(255, 255, 255), width=8 * S)
    d.polygon([(ax1 + 2 * S, cy), (ax1 - 16 * S, cy - 16 * S), (ax1 - 16 * S, cy + 16 * S)], fill=(255, 255, 255))

    draw_spaced(d, 500, 1440, "PSYCH REPORT TEMPLATES", font("Poppins-Bold.ttf", 24), 6, DARK)

    im = im.convert("RGB").resize((1000, 1500), Image.LANCZOS)
    im.save(out, quality=92)


