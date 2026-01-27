// Pin Definitions for NodeMCU (ESP8266)
const int dataPin = 13;   // D7
const int latchPin = 12;  // D6
const int clockPin = 14;  // D5

const int redLed = 5;     // D1
const int yellowLed = 4;  // D2
const int greenLed = 15;  // D8
const int buzzer = 2;     // D4 (Active Low)

// Segment patterns for 0-9
byte digits[] = {
  0b11111010, // 0
  0b01100000, // 1
  0b11011100, // 2
  0b11110100, // 3
  0b01100110, // 4
  0b10110110, // 5
  0b10111110, // 6
  0b11100000, // 7
  0b11111110, // 8
  0b11110110  // 9
};

void setup() {
  pinMode(dataPin, OUTPUT);
  pinMode(latchPin, OUTPUT);
  pinMode(clockPin, OUTPUT);
  pinMode(redLed, OUTPUT);
  pinMode(yellowLed, OUTPUT);
  pinMode(greenLed, OUTPUT);
  pinMode(buzzer, OUTPUT);
  
  digitalWrite(buzzer, LOW); // Turn buzzer off (Active Low)
  
  delay(2000); // 2-second safety delay
}

void showNumber(int num) {
  digitalWrite(latchPin, LOW);
  shiftOut(dataPin, clockPin, MSBFIRST, digits[num]);
  digitalWrite(latchPin, HIGH);
}

void loop() {
  // RED LIGHT
  digitalWrite(redLed, HIGH);
  for (int i = 9; i >= 0; i--) {
    showNumber(i);
    delay(1000);
  }
  digitalWrite(redLed, LOW);

  // YELLOW (Flashing with Buzzer)
  for (int i = 3; i > 0; i--) {
    showNumber(i);
    digitalWrite(yellowLed, HIGH);
    digitalWrite(buzzer, HIGH);
    delay(500);
    digitalWrite(yellowLed, LOW);
    digitalWrite(buzzer, LOW);
    delay(500);
  }

  // GREEN LIGHT
  digitalWrite(greenLed, HIGH);
  for (int i = 6; i >= 0; i--) {
    showNumber(i);
    delay(1000);
  }
  digitalWrite(greenLed, LOW);

  // YELLOW (Flashing with Buzzer)
  for (int i = 3; i > 0; i--) {
    showNumber(i);
    digitalWrite(yellowLed, HIGH);
    digitalWrite(buzzer, HIGH);
    delay(500);
    digitalWrite(yellowLed, LOW);
    digitalWrite(buzzer, LOW);
    delay(500);
  }
}