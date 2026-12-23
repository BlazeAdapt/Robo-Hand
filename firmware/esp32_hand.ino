#include <ESP32Servo.h>

Servo lit1;
Servo mid1;
Servo indx1;
Servo ring1;
Servo thumb1;

void setup() {
    Serial.begin(115200);
    lit1.attach(18, 500, 2400);
    mid1.attach(19, 500, 2400);
    indx1.attach(21, 500, 2400);
    ring1.attach(22, 500, 2400);
    thumb1.attach(23, 500, 2400);
}
float thumb,indx,mid,ring,lit;
void loop() {
    if (Serial.available()) {
        String data = Serial.readStringUntil('\n');

        
        
        if (sscanf(data.c_str(), "%f,%f,%f,%f,%f", &thumb, &indx, &mid,&ring,&lit) == 5) {

             ring=(fminf(ring,1.0));
             ring=155-100*ring;
             thumb=(fminf(thumb,1.0));
             thumb=35+95*thumb;
             indx=(fminf(indx,1.0));
             indx=145-100*indx;
             mid=(fminf(mid,1.0));
             mid=100*mid+10;
             lit=(fminf(lit,1.0));
             lit=30+75*lit;

             lit1.write((int)lit);
             indx1.write((int)indx);
             mid1.write((int)mid);
             ring1.write((int)ring);
             thumb1.write((int)thumb);

        }
    }
}
