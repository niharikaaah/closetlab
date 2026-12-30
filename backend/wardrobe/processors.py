"""Lightweight, local garment cut-out and illustration processing.

This intentionally uses Pillow only: no downloaded neural-network weights,
GPU runtime, hosted API, or paid service is required.
"""
from collections import deque
from io import BytesIO

from PIL import Image, ImageEnhance, ImageFilter


def _remove_light_background(image):
    """Remove a near-white studio background connected to the image edges."""
    image = image.convert("RGBA")
    width, height = image.size
    pixels = image.load()
    visited = bytearray(width * height)
    queue = deque()

    # Seed every edge pixel. Only near-white, low-saturation pixels are removed,
    # so a dark garment on a white product-photo background is preserved.
    for x in range(width):
        queue.append((x, 0))
        queue.append((x, height - 1))
    for y in range(1, height - 1):
        queue.append((0, y))
        queue.append((width - 1, y))

    while queue:
        x, y = queue.popleft()
        index = y * width + x
        if visited[index]:
            continue
        visited[index] = 1
        r, g, b, a = pixels[x, y]
        if a == 0:
            continue
        if min(r, g, b) < 205 or max(r, g, b) - min(r, g, b) > 34:
            continue
        pixels[x, y] = (r, g, b, 0)
        if x > 0: queue.append((x - 1, y))
        if x + 1 < width: queue.append((x + 1, y))
        if y > 0: queue.append((x, y - 1))
        if y + 1 < height: queue.append((x, y + 1))

    return image


def process_clothing_image(input_image_bytes):
    """Return a transparent PNG with a soft hand-inked finish."""
    with Image.open(BytesIO(input_image_bytes)) as source:
        image = source.convert("RGBA")
        image.thumbnail((1200, 1200), Image.Resampling.LANCZOS)

    # Already-transparent generated art keeps its alpha; ordinary white studio
    # photos (such as the uploaded black tee) get an edge-connected cut-out.
    if image.getchannel("A").getextrema()[0] > 0:
        image = _remove_light_background(image)

    alpha = image.getchannel("A").filter(ImageFilter.GaussianBlur(0.7))
    rgb = image.convert("RGB")
    softened = rgb.filter(ImageFilter.SMOOTH)
    inked = rgb.filter(ImageFilter.EDGE_ENHANCE_MORE)
    illustration = Image.blend(softened, inked, 0.22)
    illustration = ImageEnhance.Color(illustration).enhance(0.88)
    illustration.putalpha(alpha)

    bounds = illustration.getbbox()
    if bounds:
        illustration = illustration.crop(bounds)

    output = BytesIO()
    illustration.save(output, format="PNG", optimize=True)
    return output.getvalue()
