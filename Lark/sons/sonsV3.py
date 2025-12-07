
# sonsV3.py
from lark import Lark, Transformer
import graphviz

# ----------------------------
# 1. GRAMMAR
# ----------------------------
grammar = r"""
    start: relation+

    relation: "son" "(" NAME "," NAME ")"

    NAME: /[A-Za-z]+/

    %ignore /[ \t\f\r\n]+/
"""

# ----------------------------
# 2. TRANSFORMER → DOT FORMAT
# ----------------------------
class ToDot(Transformer):
    def start(self, rels):
        edges = "\n  ".join(rels)
        return f"digraph {{\n  {edges}\n}}"

    def relation(self, items):
        parent, child = items
        return f"{parent} -> {child}"

    def NAME(self, token):
        return str(token)

parser = Lark(grammar, parser="lalr", transformer=ToDot())

# ----------------------------
# 3. EXAMPLE INPUT
# ----------------------------
text = """son(Joao,Maria)
son(Joao,Pedro)
son(Maria,Ana)
son(Pedro, Lucas)
son(Joao, Eduarda)
son(Cassio, Eduarda)
"""

# ----------------------------
# 4. PARSE AND PRINT
# ----------------------------
dot_output = parser.parse(text)
print(dot_output)

# ----------------------------
# 5. OPTIONAL: Save to a .dot file
# ----------------------------
with open("family.dot", "w") as f:
    f.write(dot_output)

# ----------------------------
# 6. OPTIONAL: Render PNG using graphviz
# ----------------------------
g = graphviz.Source(dot_output)
g.render("family_tree", format="png", cleanup=True)

print("Generated: family.png")