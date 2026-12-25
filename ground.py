# turns what I type into a packet the spacecraft can read
def build_packet(text, seq):
    # make it lowercase and split it into words
    words = text.lower().split()

    # these commands don't need extra info so params is empty
    if words == ["heater", "on"]:
        return {"seq": seq, "name": "HEATER_ON", "params": {}}
    if words == ["heater", "off"]:
        return {"seq": seq, "name": "HEATER_OFF", "params": {}}
    if words == ["mode", "safe"]:
        return {"seq": seq, "name": "SAFE_MODE", "params": {}}
    if words == ["mode", "nominal"]:
        return {"seq": seq, "name": "RESUME_NOMINAL", "params": {}}

    # point is different because it needs a number after it
    if len(words) == 2 and words[0] == "point":
        try:
            # has to be a real number, not text
            degrees = int(words[1])
        except ValueError:
            # they typed something like "point abc"
            return None
        return {"seq": seq, "name": "POINT", "params": {"degrees": degrees}}

    # didn't match any command
    return None


# testing: should get 5 packets and 3 None
print(build_packet("heater on", 1))
print(build_packet("heater off", 2))
print(build_packet("mode safe", 3))
print(build_packet("mode nominal", 4))
print(build_packet("banana", 5))
print(build_packet("point 15", 6))
print(build_packet("point abc", 7))
print(build_packet("point", 8))