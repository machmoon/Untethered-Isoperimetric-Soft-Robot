import espnow
import wifi

print("my mac:", ":".join(f"{b:02X}" for b in wifi.radio.mac_address))

e = espnow.ESPNow()
peer = espnow.Peer(mac=b"\x98\x3D\xAE\xE7\x56\x24")
e.peers.append(peer)

last_command = None

module_id = 1
current_position = 0
current_velocity = 0.0
faults = 0
battery_voltage = 3700

# Send 10 packets of status information, then send an "end" packet to signal the receiver to stop listening
for i in range(10):
    msg = {
        "module_id": module_id,
        "last_command": last_command,
        "current_position": current_position,
        "current_velocity": current_velocity,
        "faults": faults,
        "battery_voltage": battery_voltage,
    }

    e.send(b"status:" + str(msg).encode())

e.send(b"end")