import re

text = 'She said "tea" and he said "milk".'
print(re.findall(r'"[^"]+"', text))
print(re.findall(r'".+?"', text))
