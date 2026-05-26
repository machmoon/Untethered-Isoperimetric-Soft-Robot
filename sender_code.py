import time

import board
import espnow
import wifi

from md10c import MotorEncoder

from motor_packets import clamp_throttle, decode, encode, status_packet

MODULE_ID = 1
STATUS_INTERVAL = 0.5

# Update this to the MAC printed by receiver_code.py on the controller board.
CONTROLLER_MAC = b"\x98\x3D\xAE\xE7\x5B\x5C"


def mac_to_string(mac):
    return ":".join(f"{byte:02X}" for byte in mac)


def send_status(esp_now, peer, motor, last_command):
    packet = status_packet(
        module_id=MODULE_ID,
        last_command=last_command,
        motor=motor,
        faults=0,
        battery_voltage=0,
    )
    esp_now.send(encode(packet), peer)
    print("Status:", packet)


print("Motor node; my mac:", mac_to_string(wifi.radio.mac_address))

e = espnow.ESPNow()
controller_peer = espnow.Peer(mac=CONTROLLER_MAC)
e.peers.append(controller_peer)

with MotorEncoder(
    pwm=board.GPIO8,
    dir=board.GPIO7,
    channel_a=board.GPIO5,
    channel_b=board.GPIO4,
    rotations=6679,
) as motor:
    last_command = 0
    last_status = 0

    send_status(e, controller_peer, motor, last_command)

    while True:
        if e:
            packet = e.read()
            message = decode(packet.msg)

            if message is None:
                print("Raw packet from", mac_to_string(packet.mac), packet.msg)
            elif message.get("type") == "command":
                last_command = message.get("command_id", last_command)

                if "throttle" in message:
                    motor.throttle = clamp_throttle(message["throttle"])
                    print("Throttle:", motor.throttle)

                if message.get("request_status", False):
                    send_status(e, controller_peer, motor, last_command)
                    last_status = time.monotonic()
            else:
                print("Packet:", message)

        now = time.monotonic()
        if now - last_status >= STATUS_INTERVAL:
            send_status(e, controller_peer, motor, last_command)
            last_status = now

        time.sleep(0.01)
