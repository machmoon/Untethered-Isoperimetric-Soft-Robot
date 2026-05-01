import espnow
import wifi

e = espnow.ESPNow()
packets = []

print("my mac:", ":".join(f"{b:02X}" for b in wifi.radio.mac_address))

while True:
    if e:
        packet = e.read().msg
        # print(packet)
        packets.append(packet)
        if packet == b"end":
            break

print("packets:", f"length={len(packets)}")
for packet in packets:
    print(packet.decode("utf-8"))
