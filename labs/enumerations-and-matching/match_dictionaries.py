messages = [
    {"kind": "text", "sender": "Anna", "text": "See you at six."},
    {"kind": "picture", "sender": "Omar", "file": "boat.png", "size": 2100},
    {"kind": "picture", "sender": "Mei"},
    {"kind": "sticker", "sender": "Leo"},
]
for message in messages:
    match message:
        case {"kind": "text", "sender": sender, "text": text}:
            print(f"{sender} writes: {text}")
        case {"kind": "picture", "sender": sender, "file": file}:
            print(f"{sender} sends {file}")
        case {"kind": "picture"}:
            print("A picture without a file")
        case {"kind": kind}:
            print("Unknown kind:", kind)
