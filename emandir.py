import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import serial
import time

# ==========================
# KONEKSI KE ARDUINO
# ==========================

arduino = None

try:
    arduino = serial.Serial('COM9', 9600, timeout=1)
    time.sleep(2)
    print("✅ Arduino Terhubung")
except Exception as e:
    print("❌ Arduino Tidak Terhubung")
    print(e)

# ==========================
# LOAD MODEL MEDIAPIPE
# ==========================

base_options = python.BaseOptions(
    model_asset_path="hand_landmarker.task"
)

options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=1,
    min_hand_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

detector = vision.HandLandmarker.create_from_options(options)

# ==========================
# BUKA KAMERA
# ==========================

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

status_lama = "-1"

print("===================================")
print("Program Siap")
print("Tekan Q untuk keluar")
print("===================================")

while cap.isOpened():

    success, frame = cap.read()

    if not success:
        continue

    frame = cv2.flip(frame, 1)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )

    hasil = detector.detect(mp_image)

    jumlah_jari = 0

    if hasil.hand_landmarks:

        tangan = hasil.hand_landmarks[0]

        jari = []

        # ==========================
        # JEMPOL
        # ==========================

        if tangan[4].x < tangan[3].x:
            jari.append(1)
        else:
            jari.append(0)
            

        # ==========================
        # TELUNJUK - KELINGKING
        # ==========================

        ujung = [8, 12, 16, 20]
        bawah = [6, 10, 14, 18]

        for i in range(4):

            if tangan[ujung[i]].y < tangan[bawah[i]].y:
                jari.append(1)
            else:
                jari.append(0)

        jumlah_jari = jari.count(1)

    # ==========================
    # KIRIM KE ARDUINO
    # ==========================

    data = str(jumlah_jari)

    if arduino and data != status_lama:

        try:
            arduino.write(data.encode())
            status_lama = data

        except:
            pass

    # ==========================
    # TAMPILKAN INFORMASI
    # ==========================

    cv2.putText(
        frame,
        f"Jumlah Jari : {jumlah_jari}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Hand Tracking Arduino", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ==========================
# TUTUP PROGRAM
# ==========================

cap.release()
cv2.destroyAllWindows()

if arduino:
    arduino.close()