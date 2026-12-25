import re

text = "go goal gooal goooal gal"

for pattern in [r"go?al", r"go*al", r"go+al", r"go{2}al", r"go{2,3}al"]:
    print(f"{pattern:<12}{re.findall(pattern, text)}")
