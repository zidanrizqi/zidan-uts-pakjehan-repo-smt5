import numpy as np
import cv2
import os #library digunakan untuk berinteraksi dengan operasi sistem

# Buat canvas
canvas = np.zeros((500, 500, 3), dtype="uint8")

# Gambar bentuk sederhana
center_coordinate = (250, 250)
radius = 100
white = (255, 255, 255)
thickness = 3

cv2.circle(canvas, center_coordinate, radius, white, thickness)
cv2.line(canvas, (100, 50), (250, 400), white, thickness)
cv2.line(canvas, (400, 50), (250, 400), white, thickness)

# Tampilkan
cv2.imshow("canvas", canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()

# ===== BAGIAN PENYIMPANAN =====
# folder tujuan
save_folder = r"D:\5. uinsalatiga\4. semester 5\2. computer vision pak jehan"

# Buat folder kalau belum ada
os.makedirs(save_folder, exist_ok=True)

# Gabungkan path folder + nama file
save_path = os.path.join(save_folder, "kamen_rider_logo.png")

# Simpan gambar
success = cv2.imwrite(save_path, canvas)

# Cek apakah berhasil
if success:
    print(f"Gambar berhasil disimpan di:\n{save_path}")
else:
    print(" x Gagal menyimpan gambar! Cek path atau permission drive-nya.")
