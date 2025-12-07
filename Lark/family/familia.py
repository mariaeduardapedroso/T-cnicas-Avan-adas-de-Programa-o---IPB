
from lark import Transformer, Lark
import graphviz
# ----------------------------
# 1. GRAMMAR
family_grammar = r"""
   start: relation+
   relation: KIND "(" NAME "," NAME ")"
   KIND: "father" | "mother"
   NAME: /[A-Za-z]+/

   %ignore /[ \t\f\r\n]+/
"""


    
text="""
father(A,B)
mother(C,B)
mother(D,A)
"""

class FamilyTransformer(Transformer):
    def start(self, items):
        return "digraph{\n "+"\n ".join(items) + "\n}"

    def relation(self, items):
        kind, a, b = items
        color = "blue" if kind=="father" else "red"
        return f'{a}->{b} [label="{kind}", color={color}]'
    
    def NAME(self, token):
       return token
    
    def KIND(self, token):
        return str(token)

parser = Lark(family_grammar, parser="lalr")
tree = parser.parse(text)
dot_output = FamilyTransformer().transform(tree)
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