import espnow
import wifi

print("my mac:", ":".join(f"{b:02X}" for b in wifi.radio.mac_address))

e = espnow.ESPNow()
peer = espnow.Peer(mac=b"\x98\x3D\xAE\xE7\x56\x24")
e.peers.append(peer)

e.send("Starting...")
for i in range(10):
    e.send(str(i) * 20)
e.send(b"end")
