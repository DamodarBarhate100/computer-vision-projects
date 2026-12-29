#include <Arduino.h>

int const red = 27;
int const green = 26;
int const blue = 25;

void setup() {
    Serial.begin(115200);
    pinMode(red,OUTPUT);
    pinMode(green,OUTPUT);
    pinMode(blue,OUTPUT);
}

void loop() {
    if(Serial.available()>0){
        int b, g, r;
        if (sscanf(Serial.readStringUntil('\n').c_str(), "%d,%d,%d", &b, &g, &r) == 3) {
            Serial.print("b:");
            Serial.print(b);
            Serial.print(",g:");
            Serial.print(g);  
            Serial.print(",r:");
            Serial.println(r);
            analogWrite(red,r);
            analogWrite(green,g);
            analogWrite(blue,b);
        }
    }

}

 