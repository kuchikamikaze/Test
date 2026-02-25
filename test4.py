import cv2, time, pyautogui
from cvzone.HandTrackingModule import HandDetector

kamera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
detektor = HandDetector(detectionCon=0.7, maxHands=1)

waktu_jeda = 0.1
terakhir_lompat = 0
sedang_nunduk = False

while True:
    berhasil, frame = kamera.read()
    if not berhasil:
        break

    tangan, frame = detektor.findHands(frame, flipType=True)

    pesan = "Tangan tidak terdeteksi"

    if tangan:
        jari = detektor.fingersUp(tangan[0])
        # jari = [jempol, telunjuk, tengah, manis, kelingking]

        telunjuk = jari[1] == 1
        tengah = jari[2] == 1
        lainnya = sum(jari) == (jari[1] + jari[2])  # pastikan hanya itu yang naik

        # ☝️ Telunjuk saja → LOMPAT
        if telunjuk and not tengah and lainnya:
            pesan = "Telunjuk: LOMPAT"
            if time.time() - terakhir_lompat > waktu_jeda:
                pyautogui.press("space")
                terakhir_lompat = time.time()

            if sedang_nunduk:
                pyautogui.keyUp("down")
                sedang_nunduk = False

        # ✌️ Telunjuk + Tengah → NUNDUK
        elif telunjuk and tengah and lainnya:
            pesan = "Telunjuk + Tengah: NUNDUK"
            if not sedang_nunduk:
                pyautogui.keyDown("down")
                sedang_nunduk = True

        else:
            pesan = "Gerakan lain: tidak ada aksi"
            if sedang_nunduk:
                pyautogui.keyUp("down")
                sedang_nunduk = False

    cv2.putText(
        frame,
        pesan,
        (30, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0,
        (255, 255, 255),
        3
    )

    cv2.imshow("Kontrol Dino - Gesture", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

if sedang_nunduk:
    pyautogui.keyUp("down")

kamera.release()
cv2.destroyAllWindows()
