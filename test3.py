import cv2, time, pyautogui
from cvzone.HandTrackingModule import HandDetector

# Gunakan indeks 0 untuk kamera bawaan
kamera = cv2.VideoCapture(0)
detektor = HandDetector(detectionCon=0.7, maxHands=1)

# Definisi gerakan jari (1 = terbuka, 0 = tertutup)
tombol_aksi = {
    (1, 0, 0, 0, 0): ("f5",    "Mulai presentasi"),
    (0, 1, 0, 0, 0): ("right", "Slide berikutnya"),
    (0, 1, 1, 0, 0): ("left",  "Slide sebelumnya"),
    (1, 1, 1, 1, 1): ("esc",   "Berhenti presentasi"),
}

waktu_jeda = 0.5
terakhir_aksi = 0
gesture_terakhir = None

while True:
    berhasil, frame = kamera.read()
    if not berhasil:
        print("Gagal mengakses kamera")
        break

    tangan, frame = detektor.findHands(frame, flipType=True)
    pesan = "Siap menerima perintah"

    if tangan:
        gesture = tuple(detektor.fingersUp(tangan[0]))
        if gesture in tombol_aksi:
            tombol, deskripsi = tombol_aksi[gesture]
            pesan = deskripsi

            # Cegah penekanan berulang yang terlalu cepat
            if gesture != gesture_terakhir and (time.time() - terakhir_aksi) > waktu_jeda:
                pyautogui.press(tombol)
                terakhir_aksi = time.time()
                gesture_terakhir = gesture
        else:
            gesture_terakhir = None # Reset jika tangan berubah ke posisi lain

    cv2.putText(frame, pesan, (30, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
    cv2.imshow("Kontrol PowerPoint - Gesture", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

kamera.release()
cv2.destroyAllWindows()