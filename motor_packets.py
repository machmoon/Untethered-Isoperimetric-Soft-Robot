import json


def encode(packet):
    return json.dumps(packet).encode("utf-8")


def decode(raw_packet):
    try:
        return json.loads(raw_packet.decode("utf-8"))
    except (AttributeError, ValueError):
        return None


def clamp_throttle(value):
    if value is None:
        return None
    return max(-1.0, min(1.0, float(value)))


def status_packet(module_id, last_command, motor, faults=0, battery_voltage=0):
    return {
        "type": "status",
        "module_id": module_id,
        "last_command": last_command,
        "current_position": motor.position,
        "current_velocity": motor.rpm,
        "throttle": motor.throttle,
        "faults": faults,
        "battery_voltage": battery_voltage,
    }
