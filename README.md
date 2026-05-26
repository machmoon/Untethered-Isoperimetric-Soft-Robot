# Untethered-Isoperimetric-Soft-Robot

CircuitPython ESP-NOW examples for two ESP32 boards.

Files:
- `receiver_code.py`: controller board that prints motor status and sends commands over ESP-NOW
- `sender_code.py`: motor board that uses `md10c.MotorEncoder`, receives commands, and streams status
- `motor_packets.py`: shared JSON packet helpers used by both boards

# Mac - find your port first
ls /dev/tty.*

# Then connect (replace with your actual port)
screen /dev/tty.usbmodem101 115200

There is a main ESP32 connected to a laptop/desktop to receive commands, and then all the rest would be children's ESP32s, which would communicate to the main via ESP-NOW.

Packets include the following information in a JSON (later we could switch to binary):
- module id (int)
- last command executed (int)
- current position (read from the encoder) (int)
- current velocity (float)
- faults (leave this blank for now we can go over faults later) (bitmask)
- battery voltage in milivolts (int)

Current packet types:
- Motor status: `{"type": "status", "module_id": 1, "last_command": 0, "current_position": 0, "current_velocity": 0.0, "throttle": null, "faults": 0, "battery_voltage": 0}`
- Motor command: `{"type": "command", "command_id": 1, "throttle": 0.25}`

Setup:
1. Run `receiver_code.py` on the controller ESP32 and note the printed MAC address.
2. Put that MAC in `CONTROLLER_MAC` inside `sender_code.py`.
3. Run `sender_code.py` on the motor ESP32.
4. In the controller serial terminal, type commands like `0.25`, `throttle -0.5`, `stop`, or `status`.

Future Plans:
I would say write some code so that we can have  2 or more ESP's streaming to the "main ESP" these packets.  You can also figure out how we want to dispatch all this info the laptop too.  Like should we dispatch as soon as we hear from the child ESP or should have a loop that dispatches every X amount of seconds?  or should we collect info from maybe like 2 or 3 ESP's and then send it?  I'm not 100% sure what the best way is but we can try a few things out and see what works best.
