import cv2, time, pyautogui
from cvzone.HandTrackingModule import HandDetector

kamera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
detektor = HandDetector(detectionCon=0.7, maxHands=1)

waktu_jeda = 0.3
terakhir_aksi = 0

while True:
    berhasil, frame = kamera.read()
    if not berhasil:
        break

    tangan, frame = detektor.findHands(frame, flipType=True)

    pesan = "Tangan tidak terdeteksi"
    if tangan:
        jumlah_jari = sum(detektor.fingersUp(tangan[0]))

        if jumlah_jari == 5:
            pesan = "Telapak terbuka: LOMPAT"
            if time.time() - terakhir_aksi > waktu_jeda:
                pyautogui.press("space")
                terakhir_aksi = time.time()
        elif jumlah_jari == 0:
            pesan = "Tangan menggenggam: TIDAK LOMPAT"
        else:
            pesan = f"Gerakan lain ({jumlah_jari} jari): tidak ada aksi"

    cv2.putText(
        frame,
        pesan,
        (30, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0,
        (255, 255, 255),
        3
    )

    cv2.imshow("Sesi 3 - Kontrol Dino", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

kamera.release()
cv2.destroyAllWindows()
