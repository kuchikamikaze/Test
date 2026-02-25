import cv2
from cvzone.HandTrackingModule import HandDetector

kamera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
detektor = HandDetector(detectionCon=0.7, maxHands=2)

while True:
    berhasil, frame = kamera.read()
    if not berhasil:
        break
    
    tangan, frame = detektor.findHands(frame, flipType=True)

    pesan = "Tangan tidak terdeteksi"
    if tangan:
        total_jari = 0
        # Melakukan perulangan untuk setiap tangan yang terdeteksi (maksimal 2)
        for t in tangan:
            jari_terangkat = detektor.fingersUp(t)
            total_jari += sum(jari_terangkat)
        
        pesan = f"Total jari terbuka: {total_jari}"

    cv2.putText(frame, pesan, (30, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 1.3, (255, 255, 255), 3)
    cv2.imshow("Sesicls 1 - Hitung Jari", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

kamera.release()
cv2.destroyAllWindows()