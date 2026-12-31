#include "DHTesp.h"

const int DHT_PIN = 15;
const int LED_PIN = 2;
const float TEMP_LIMIT = 30.0;

DHTesp dht;

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  dht.setup(DHT_PIN, DHTesp::DHT22);
}

void loop() {
  TempAndHumidity data = dht.getTempAndHumidity();
  bool alert = data.temperature > TEMP_LIMIT;
  digitalWrite(LED_PIN, alert ? HIGH : LOW);

  Serial.printf("Temp: %.1f C  Humidity: %.1f %%  Alert: %s\n",
                data.temperature, data.humidity, alert ? "YES" : "NO");
  delay(3000);
}