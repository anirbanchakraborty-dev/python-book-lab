"""A model of a message on its way through the layers. Nothing is sent."""

MESSAGE = "GET /weather?town=Oslo HTTP/1.1"
PIECE = 12  # characters in one packet, very few, so that three are needed


def wrap(message):
    """Cut the message up and put each piece in two envelopes."""
    packets = []
    for start in range(0, len(message), PIECE):
        segment = {"to port": 8000, "first": start, "data": message[start:][:PIECE]}
        packets.append({"to address": "127.0.0.1", "data": segment})
    return packets


def unwrap(packets):
    """Take the pieces out, put them in order and join them."""
    segments = [packet["data"] for packet in packets]
    segments.sort(key=lambda segment: segment["first"])
    return "".join(segment["data"] for segment in segments)


packets = wrap(MESSAGE)
packets.reverse()  # packets may arrive in another order
for packet in packets:
    print("packet for", packet["to address"])
    segment = packet["data"]
    print(
        "    segment for port", segment["to port"], "from character", segment["first"]
    )
    print("        data", repr(segment["data"]))
print("joined:", unwrap(packets))
print("the same message:", unwrap(packets) == MESSAGE)
