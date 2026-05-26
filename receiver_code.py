import sys
import time

import espnow
import supervisor
import wifi

from motor_packets import clamp_throttle, decode, encode


def mac_to_string(mac):
    return ":".join(f"{byte:02X}" for byte in mac)


def add_peer(mac):
    peer = espnow.Peer(mac=bytes(mac))
    e.peers.append(peer)
    print("Added motor peer:", mac_to_string(mac))
    return peer


def print_help():
    print("Commands over USB serial:")
    print("  throttle <value>  set motor throttle from -1.0 to 1.0")
    print("  <value>           shorthand for throttle, like 0.25 or -0.5")
    print("  stop              turn motor output off")
    print("  status            request an immediate status packet")
    print("Waiting for motor status packets...")


def read_serial_line(buffer):
    while supervisor.runtime.serial_bytes_available:
        char = sys.stdin.read(1)
        if char in ("\r", "\n"):
            line = buffer.strip()
            return "", line
        buffer += char
    return buffer, None


def command_from_line(command_id, line):
    parts = line.split()
    if not parts:
        return None

    command = parts[0].lower()

    if command in ("stop", "off"):
        return {"type": "command", "command_id": command_id, "throttle": None}

    if command == "status":
        return {"type": "command", "command_id": command_id, "request_status": True}

    if command in ("throttle", "speed", "t"):
        if len(parts) < 2:
            print("Missing throttle value")
            return None
        value = parts[1]
    else:
        value = command

    try:
        throttle = clamp_throttle(value)
    except ValueError:
        print("Unknown command:", line)
        return None

    return {"type": "command", "command_id": command_id, "throttle": throttle}


def send_command(peer, packet):
    e.send(encode(packet), peer)
    print("Sent:", packet)


e = espnow.ESPNow()
motor_peer = None
command_id = 0
serial_buffer = ""

print("Controller; my mac:", mac_to_string(wifi.radio.mac_address))
print_help()

while True:
    if e:
        packet = e.read()
        message = decode(packet.msg)

        if motor_peer is None:
            motor_peer = add_peer(packet.mac)

        if message is None:
            print("Raw packet from", mac_to_string(packet.mac), packet.msg)
        elif message.get("type") == "status":
            print("Status:", message)
        else:
            print("Packet:", message)

    serial_buffer, line = read_serial_line(serial_buffer)
    if line:
        if motor_peer is None:
            print("No motor peer yet; wait for a status packet first.")
        else:
            command_id += 1
            command = command_from_line(command_id, line)
            if command is None:
                command_id -= 1
            else:
                send_command(motor_peer, command)

    time.sleep(0.01)
