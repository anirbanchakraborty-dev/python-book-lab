"""Takes an address apart, and builds one from values."""

from urllib.parse import parse_qs, urlencode, urlsplit

parts = urlsplit("http://127.0.0.1:8000/weather?town=Oslo&day=1")
print("scheme:", parts.scheme)
print("host:  ", parts.hostname)
print("port:  ", parts.port)
print("path:  ", parts.path)
print("query: ", parts.query, parse_qs(parts.query))

for town in ["São Paulo", "Oslo&day=2"]:
    joined = f"town={town}&day=1"
    encoded = urlencode({"town": town, "day": 1})
    print()
    print("joined: ", joined, parse_qs(joined))
    print("encoded:", encoded, parse_qs(encoded))
