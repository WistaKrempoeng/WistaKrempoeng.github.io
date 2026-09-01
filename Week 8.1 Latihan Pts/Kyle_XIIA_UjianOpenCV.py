#Nomor 1 Membaca (load) file foto menggunakan cv2.imread() dan menampilkan foto asli dalam sebuah jendela (window) menggunakan cv2.imshow().
import cv2 as cv

result = cv.imread('ayam.jpg')



# 2.Melakukan crop (memotong) pada foto sehingga hanya menampilkan bagian tertentu sesuai instruksi guru/soal (contoh: bagian tengah foto atau area wajah), menggunakan teknik slicing array pada OpenCV.
print(result.shape)
y_start = 200
y_end = 500

x_start = 20
x_end = 450

cropped= result[x_start:x_end, y_start:y_end]

#3.Menambahkan teks pada foto menggunakan cv2.putText() — teks berisi nama siswa masing-masing, ditempatkan pada posisi yang terbaca jelas
#  (tidak menutupi objek utama foto)

result = cv.imread("ayam.jpg")
tinggi,lebar,_= result.shape


text ="Kyle ethan widjaja"
font = cv.FONT_ITALIC
tickness = 1
textColor = (255,255,255)
textFontSize = 0.5
cv.putText(cropped,text,(90, tinggi-675), font, textFontSize,
           textColor,tickness,cv.LINE_AA)

#4.Menerapkan minimal satu efek pada foto, dipilih salah satu atau lebih: grayscale (cv2.cvtColor),
#  blur (cv2.GaussianBlur), atau efek sepia/brightness-contrast (operasi piksel/cv2.convertScaleAbs).

black_and_white_filtered = cv.cvtColor(cropped, cv.COLOR_BGR2GRAY)
gaussian_blur = cv.GaussianBlur(black_and_white_filtered,(5,5),0)
contrast = cv.convertScaleAbs(gaussian_blur,dst=gaussian_blur )

#Menyimpan hasil akhir foto yang sudah di-crop, diberi teks, dan diberi efek ke sebuah file baru menggunakan cv2.imwrite() (contoh nama file: hasil_edit.jpg).

newFileName= "Hasil_edit.jpg"
cv.imwrite(newFileName, contrast)
print(f"Image saved as {newFileName}")

cv.imshow("result",contrast)
cv.waitKey(0)
cv.destroyAllWindows