// --- KODE ARDUINO UNTUK 5 LAMPU (PIN 12, 11, 10, 9, 8) ---

int pinLampu[] = {12, 11, 10, 9, 8}; 

void setup() {
  Serial.begin(9600);    // Membuka komunikasi serial data dengan VS Code
  
  // Mengaktifkan kelima pin sebagai OUTPUT listrik
  for (int i = 0; i < 5; i++) {
    pinMode(pinLampu[i], OUTPUT);
    digitalWrite(pinLampu[i], LOW); // Kondisi awal: Semua lampu MATI
  }
}

void loop() {
  // Membaca kiriman jumlah jari ('0' sampai '5') dari kamera VS Code
  if (Serial.available() > 0) {
    char jumlahJari = Serial.read(); 
    
    if (jumlahJari >= '0' && jumlahJari <= '5') {
      int targetNyala = jumlahJari - '0'; // Mengubah karakter teks menjadi angka asli
      
      // Logika menyalakan lampu sesuai jumlah jari terbuka
      for (int i = 0; i < 5; i++) {
        if (i < targetNyala) {
          digitalWrite(pinLampu[i], HIGH); // Nyalakan lampu
        } else {
          digitalWrite(pinLampu[i], LOW);  // Matikan lampu sisanya
        }
      }
    }
  }
}