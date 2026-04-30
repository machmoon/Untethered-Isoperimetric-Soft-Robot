# Untethered-Isoperimetric-Soft-Robot

CircuitPython ESP-NOW examples for two ESP32 boards.

Files:
- `receiver_code.py`: receiver that collects packets until it sees `b'end'`
- `sender_code.py`: sender that transmits a short numbered sequence to the receiver


There is a main ESP32 connected to a laptop/desktop to receive commands, and then all the rest would be children's ESP32s, which would communicate to the main via ESP-NOW.

Packets include the following information in a JSON (later we could switch to binary):
- module id (int)
- last command executed (int)
- current position (read from the encoder) (int)
- current velocity (float)
- faults (leave this blank for now we can go over faults later) (bitmask)
- battery voltage in milivolts (int)

Future Plans:
I would say write some code so that we can have  2 or more ESP's streaming to the "main ESP" these packets.  You can also figure out how we want to dispatch all this info the laptop too.  Like should we dispatch as soon as we hear from the child ESP or should have a loop that dispatches every X amount of seconds?  or should we collect info from maybe like 2 or 3 ESP's and then send it?  I'm not 100% sure what the best way is but we can try a few things out and see what works best.
