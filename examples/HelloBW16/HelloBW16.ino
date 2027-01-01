// Uji build tanpa komponen tambahan. Buka Serial Monitor pada 115200 baud.
void setup() {
  Serial.begin(115200);
}

void loop() {
  Serial.println("Halo dari BW16!");
  delay(1000);
}
