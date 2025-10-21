import cv2
import numpy as np
import os

# Buat folder hasil export 
output_folder = "hasil_transformasi"
os.makedirs(output_folder, exist_ok=True)

# Menampilkan gambar asli
image = cv2.imread("kamen_rider_logo.png")
cv2.imshow("Original", image)
cv2.imwrite(os.path.join(output_folder, "original.png"), image)

# === TRANSLASI (geser posisi) ===
# Geser bawah kanan
M = np.float32([[1, 0, 25], [0, 1, 50]])
shifted_down_right = cv2.warpAffine(image, M, (image.shape[1], image.shape[0]))
cv2.imshow("Geser bawah kanan", shifted_down_right)
cv2.imwrite(os.path.join(output_folder, "geser_bawah_kanan.png"), shifted_down_right)

# Geser atas kiri
M = np.float32([[1, 0, -50], [0, 1, -90]])
shifted_up_left = cv2.warpAffine(image, M, (image.shape[1], image.shape[0]))
cv2.imshow("Geser atas kiri", shifted_up_left)
cv2.imwrite(os.path.join(output_folder, "geser_atas_kiri.png"), shifted_up_left)

# === ROTASI (putar gambar) ===
(h, w) = image.shape[:2]
center = (w // 2, h // 2)
M = cv2.getRotationMatrix2D(center, 45, 0.5)
rotated = cv2.warpAffine(image, M, (w, h))
cv2.imshow("Rotasi 45 Derajat", rotated)
cv2.imwrite(os.path.join(output_folder, "rotasi_45_derajat.png"), rotated)

# === RESIZE (ubah ukuran) ===
# Resize lebar
r = 150.0 / image.shape[1]
dim = (150, int(image.shape[0] * r))
resized_width = cv2.resize(image, dim, interpolation=cv2.INTER_AREA)
cv2.imshow("Resize Lebar", resized_width)
cv2.imwrite(os.path.join(output_folder, "resize_lebar.png"), resized_width)

# Resize tinggi
r = 50.0 / image.shape[0]
dim = (int(image.shape[1] * r), 50)
resized_height = cv2.resize(image, dim, interpolation=cv2.INTER_AREA)
cv2.imshow("Resize Tinggi", resized_height)
cv2.imwrite(os.path.join(output_folder, "resize_tinggi.png"), resized_height)

# === CROPPING ===
cropped = image[100:120, 240:335]
cv2.imshow("Crop", cropped)
cv2.imwrite(os.path.join(output_folder, "cropped.png"), cropped)

cv2.waitKey(0)
cv2.destroyAllWindows()
