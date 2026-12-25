import secrets

code = secrets.token_hex(32)

with open("keys/ground.key", "w") as file:
    file.write(code)

print("Key saved")