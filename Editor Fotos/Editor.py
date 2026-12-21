import cv2
import numpy as np
from PIL import Image
from rembg import remove
import io

# ---------- CONFIG ----------
INPUT_IMAGE = r"C:\Users\admin\Desktop\Programacion\Editor Fotos\foto_original.jpg"
OUTPUT_IMAGE = r"C:\Users\admin\Desktop\Programacion\Editor Fotos\foto_documento.jpg"

DPI = 300
CM_TO_INCH = 2.54
SIZE_PX = int((5 / CM_TO_INCH) * DPI)

# ---------- REMOVE BACKGROUND (IA) ----------
with open(INPUT_IMAGE, "rb") as f:
    input_bytes = f.read()

output_bytes = remove(input_bytes)

img = Image.open(io.BytesIO(output_bytes)).convert("RGBA")

# ---------- FONDO BLANCO ----------
white_bg = Image.new("RGBA", img.size, (255, 255, 255, 255))
img = Image.alpha_composite(white_bg, img).convert("RGB")

# ---------- DETECCIÓN DE ROSTRO ----------
open_cv_img = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
gray = cv2.cvtColor(open_cv_img, cv2.COLOR_BGR2GRAY)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

faces = face_cascade.detectMultiScale(gray, 1.1, 5)

if len(faces) == 0:
    raise ValueError("No se detectó rostro")

x, y, w, h = max(faces, key=lambda f: f[2] * f[3])

# Expandir para cabeza completa
pad_x = int(w * 0.45)
pad_y = int(h * 0.6)

x1 = max(0, x - pad_x)
y1 = max(0, y - pad_y)
x2 = min(open_cv_img.shape[1], x + w + pad_x)
y2 = min(open_cv_img.shape[0], y + h + pad_y)

crop = open_cv_img[y1:y2, x1:x2]

# ---------- REDIMENSIONAR ----------
final = cv2.resize(crop, (SIZE_PX, SIZE_PX))

# ---------- GUARDAR ----------
final_pil = Image.fromarray(cv2.cvtColor(final, cv2.COLOR_BGR2RGB))
final_pil.save(OUTPUT_IMAGE, dpi=(DPI, DPI))

print("✅ Foto creada con fondo blanco:", OUTPUT_IMAGE)
