import numpy as np
import cv2
import os

# Buat folder output agar hasil tersimpan rapi
output_folder = "hasil_bitwise"
os.makedirs(output_folder, exist_ok=True)

# Buat rectangle dan circle
rectangle = np.zeros((300, 300), dtype="uint8")
cv2.rectangle(rectangle, (25, 25), (275, 275), 255, -1)
cv2.imshow("Rectangle", rectangle)
cv2.imwrite(os.path.join(output_folder, "rectangle.png"), rectangle)

circle = np.zeros((300, 300), dtype="uint8")
cv2.circle(circle, (150, 150), 150, 255, -1)
cv2.imshow("Circle", circle)
cv2.imwrite(os.path.join(output_folder, "circle.png"), circle)

# Bitwise AND
bitwiseAnd = cv2.bitwise_and(rectangle, circle)
cv2.imshow("AND", bitwiseAnd)
cv2.imwrite(os.path.join(output_folder, "bitwise_and.png"), bitwiseAnd)
cv2.waitKey(0)

# Bitwise OR
bitwiseOr = cv2.bitwise_or(rectangle, circle)
cv2.imshow("OR", bitwiseOr)
cv2.imwrite(os.path.join(output_folder, "bitwise_or.png"), bitwiseOr)
cv2.waitKey(0)

# Bitwise XOR
bitwiseXor = cv2.bitwise_xor(rectangle, circle)
cv2.imshow("XOR", bitwiseXor)
cv2.imwrite(os.path.join(output_folder, "bitwise_xor.png"), bitwiseXor)
cv2.waitKey(0)

# Bitwise NOT
bitwiseNot = cv2.bitwise_not(circle)
cv2.imshow("NOT", bitwiseNot)
cv2.imwrite(os.path.join(output_folder, "bitwise_not.png"), bitwiseNot)
cv2.waitKey(0)

cv2.destroyAllWindows()
