"""Follows one line of source text to a tree, to bytecode and to a result."""

import ast
import dis

source = "price * count + 2"
print("The text:", source)

tree = ast.parse(source, mode="eval")
print("\nThe tree")
print(ast.dump(tree.body, indent=4))

code = compile(tree, "a line", "eval")
print("\nThe bytecode, as numbers in memory:", len(code.co_code), "bytes")
print("The bytecode, as names")
dis.dis(code)

# eval runs any text it is given, so it is used here only on the text at the top.
print("\nThe result:", eval(code, {"price": 5, "count": 3}))
