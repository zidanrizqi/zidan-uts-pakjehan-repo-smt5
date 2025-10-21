import cv2
import numpy as np
import os

# Buat folder output (otomatis kalau belum ada)
output_folder = "aritmatika_transform"
os.makedirs(output_folder, exist_ok=True)

# Baca gambar
image = cv2.imread("kamen_rider_logo.png")
cv2.imshow("Original", image)

# === Tambah brightness ===
M = np.ones(image.shape, dtype="uint8") * 100
added = cv2.add(image, M)
cv2.imshow("Added", added)

# Simpan hasil tambah brightness
added_path = os.path.join(output_folder, "added_brightness.png")
cv2.imwrite(added_path, added)

# === Kurangi brightness ===
M = np.ones(image.shape, dtype="uint8") * 50
subtracted = cv2.subtract(image, M)
cv2.imshow("Subtracted", subtracted)

# Simpan hasil kurangi brightness
subtracted_path = os.path.join(output_folder, "subtracted_brightness.png")
cv2.imwrite(subtracted_path, subtracted)

# Tampilkan hasil di layar
cv2.waitKey(0)
cv2.destroyAllWindows()

# ---- Print hasil aritmatika di terminal ----
print("max of 255:", cv2.add(np.uint8([200]), np.uint8([100])))  # hasil saturasi
print("min of 0:", cv2.subtract(np.uint8([50]), np.uint8([100])))  # hasil saturasi

# ini pakai operasi numpy biasa (wrap around)
print("wrap around (200+100):", np.uint8([200]) + np.uint8([100]))
print("wrap around (50-100):", np.uint8([50]) - np.uint8([100]))

# Konfirmasi di terminal
print(f"\n✅ Hasil berhasil disimpan di folder: {os.path.abspath(output_folder)}")
