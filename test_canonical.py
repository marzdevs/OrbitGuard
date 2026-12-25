import json

# The command: message 7, point to 15 degrees
packet = {
    "seq": 7,
    "name": "POINT",
    "params": {"degrees": 15},
}

# Open params, then degrees, to get just the number
print(packet["params"]["degrees"])

# Turn the packet into text: labels A to Z, no spaces
canonical = json.dumps(packet, sort_keys=True, separators=(",", ":"))
# The correct text, typed by hand
expected = '{"name":"POINT","params":{"degrees":15},"seq":7}'

# Stops with an error if the two texts are different
assert canonical == expected
print("PASS")