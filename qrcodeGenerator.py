import qrcode
import os

url = input("Enter the URL to generate QR code: ").strip()

folder = "C:\\Users\\91941\\OneDrive\\Documents\\OneDrive\\Desktop\\New folder"
base_name = "qrcode"
extension = ".png"

i = 1
while os.path.exists(os.path.join(folder, f"{base_name}_{i}{extension}")):
    i += 1

file_path = os.path.join(folder, f"{base_name}_{i}{extension}")

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file_path)

print(f"QR code saved to {file_path}")
#this will open the generated QR code image file using the default image viewer on the system
os.startfile(file_path)