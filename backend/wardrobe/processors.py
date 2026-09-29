import os
import io
import urllib.request
import numpy as np
import cv2
import onnxruntime as ort
from PIL import Image

# Path for downloading and caching u2net model locally
MODEL_DIR = os.path.join(os.path.expanduser("~"), ".u2net")
MODEL_PATH = os.path.join(MODEL_DIR, "u2net.onnx")
MODEL_URL = "https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net.onnx"


def get_onnx_session():
    """Ensure u2net.onnx exists and initialize ONNX Runtime session."""
    if not os.path.exists(MODEL_PATH):
        os.makedirs(MODEL_DIR, exist_ok=True)
        print(f"Downloading u2net.onnx to {MODEL_PATH}...")
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
        print("Model downloaded successfully!")
    return ort.InferenceSession(MODEL_PATH, providers=["CPUExecutionProvider"])


# Initialize ONNX Session at startup
session = get_onnx_session()


def remove_background_onnx(pil_img):
    """Pure ONNX implementation of u2net background removal."""
    orig_w, orig_h = pil_img.size

    # Preprocess image for U2Net (RGB, 320x320, normalized)
    img_resized = pil_img.convert("RGB").resize((320, 320), Image.BILINEAR)
    img_np = np.array(img_resized).astype(np.float32) / 255.0

    # Normalize (ImageNet mean & std)
    mean = np.array([0.485, 0.456, 0.406], dtype=np.float32)
    std = np.array([0.229, 0.224, 0.225], dtype=np.float32)
    img_np = (img_np - mean) / std

    # Change data shape: (H, W, C) -> (1, C, H, W)
    img_np = img_np.transpose((2, 0, 1))
    img_np = np.expand_dims(img_np, axis=0)

    # Run inference
    input_name = session.get_inputs()[0].name
    output_name = session.get_outputs()[0].name
    preds = session.run([output_name], {input_name: img_np})[0]

    # Post-process alpha mask
    mask = preds[0][0]
    mask = (mask - mask.min()) / (mask.max() - mask.min() + 1e-8)  # normalize 0 to 1
    mask_pil = Image.fromarray((mask * 255).astype(np.uint8)).resize(
        (orig_w, orig_h), Image.BILINEAR
    )

    # Apply alpha channel
    result_img = pil_img.convert("RGBA")
    result_img.putalpha(mask_pil)
    return result_img


def process_clothing_image(input_image_bytes):
    # Load original image
    pil_img = Image.open(io.BytesIO(input_image_bytes))

    # 1. Background removal using ONNX directly
    nobg_pil = remove_background_onnx(pil_img)

    # Convert to OpenCV format (BGRA)
    np_img = np.array(nobg_pil)
    bgr = cv2.cvtColor(np_img, cv2.COLOR_RGBA2BGR)
    alpha = np_img[:, :, 3]

    # 2. Vector-style Illustration Filter
    color = cv2.bilateralFilter(bgr, d=9, sigmaColor=75, sigmaSpace=75)

    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    blur = cv2.medianBlur(gray, 7)
    edges = cv2.adaptiveThreshold(
        blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 2
    )
    edges = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    cartoon_bgr = cv2.bitwise_and(color, edges)

    # Re-apply transparency
    b, g, r = cv2.split(cartoon_bgr)
    cartoon_rgba = cv2.merge([r, g, b, alpha])

    # Return PNG bytes
    result_pil = Image.fromarray(cartoon_rgba)
    buffer = io.BytesIO()
    result_pil.save(buffer, format="PNG")
    return buffer.getvalue()