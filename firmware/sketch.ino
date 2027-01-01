#include <WiFi.h>
#include <PubSubClient.h>
#include "DHTesp.h"

const int DHT_PIN = 15;
const int LED_PIN = 2;
const float TEMP_LIMIT = 30.0;
const char* BROKER = "broker.hivemq.com";
const char* TOPIC = "daarsh1104/smarthome/sensor";

DHTesp dht;
WiFiClient wifiClient;
PubSubClient mqtt(wifiClient);

void connectMQTT() {
  while (!mqtt.connected()) {
    String id = "esp32-daarsh-" + String(random(10000));
    if (mqtt.connect(id.c_str())) Serial.println("MQTT connected");
    else delay(2000);
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  dht.setup(DHT_PIN, DHTesp::DHT22);

  WiFi.begin("Wokwi-GUEST", "", 6);
  while (WiFi.status() != WL_CONNECTED) delay(500);
  Serial.println("WiFi connected");

  mqtt.setServer(BROKER, 1883);
}

void loop() {
  if (!mqtt.connected()) connectMQTT();
  mqtt.loop();

  TempAndHumidity data = dht.getTempAndHumidity();
  bool alert = data.temperature > TEMP_LIMIT;
  digitalWrite(LED_PIN, alert ? HIGH : LOW);

  char payload[100];
  snprintf(payload, sizeof(payload),
           "{\"temperature\":%.1f,\"humidity\":%.1f,\"alert\":%s}",
           data.temperature, data.humidity, alert ? "true" : "false");
  mqtt.publish(TOPIC, payload);
  Serial.println(payload);
  delay(3000);
}