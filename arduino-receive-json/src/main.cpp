#include <Arduino.h>
#include <ArduinoJson.h>

int speed_top_left = 0;
int speed_top_right = 0;
int speed_bottom_left = 0;
int speed_bottom_right = 0;

void setup()
{
  Serial.begin(9600);

  pinMode(LED_BUILTIN, OUTPUT);
  digitalWrite(LED_BUILTIN, LOW);

  while (!Serial)
  {
    continue;
  }
}

void loop()
{
  if (Serial.available() > 0)
  {
    StaticJsonDocument<300> doc;
    DeserializationError error = deserializeJson(doc, Serial);

    if (error == DeserializationError::Ok)
    {
      speed_top_left = doc["speed_top_left"].as<int>();
      speed_top_right = doc["speed_top_right"].as<int>();
      speed_bottom_left = doc["speed_bottom_left"].as<int>();
      speed_bottom_right = doc["speed_bottom_right"].as<int>();

      // Serial.println("=== Received Motor Speeds ===");
      // Serial.print("Top Left: ");
      // Serial.println(speed_top_left);
      // Serial.print("Top Right: ");
      // Serial.println(speed_top_right);
      // Serial.print("Bottom Left: ");
      // Serial.println(speed_bottom_left);
      // Serial.print("Bottom Right: ");
      // Serial.println(speed_bottom_right);
      // Serial.println("=============================");
      if (speed_top_left == 25 &&
          speed_top_right == 25 &&
          speed_bottom_left == 25 &&
          speed_bottom_right == 25)
      {
        digitalWrite(LED_BUILTIN, HIGH);
        delay(100);
      }

    }
    else
    {
      // Serial.print("JSON parsing failed: ");
      // Serial.println(error.c_str());
      while (Serial.available() > 0)
      {
        Serial.read();
      }
    }
  }else{
    digitalWrite(LED_BUILTIN, LOW);
  }
}
