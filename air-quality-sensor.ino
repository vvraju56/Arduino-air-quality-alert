#define MQ135_PIN A0

#define DANGER_THRESHOLD 300

void setup() {
  Serial.begin(9600);
  pinMode(MQ135_PIN, INPUT);
  Serial.println("Air Quality Monitor Ready");
}

void loop() {
  int airQuality = analogRead(MQ135_PIN);
  
  if (airQuality > DANGER_THRESHOLD) {
    Serial.println("DANGER");
  } else {
    Serial.println("SAFE");
  }
  
  delay(1000);
}
