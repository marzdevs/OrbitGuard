import json

packet = {
    "seq": 7,
    "name": "POINT",
    "params": {"degrees": 15},
}

print(packet["params"]["degrees"])


print(json.dumps(packet, sort_keys=True, separators=(",", ":")))