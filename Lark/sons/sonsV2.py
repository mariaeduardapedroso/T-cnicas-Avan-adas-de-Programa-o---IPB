from lark import Lark, Transformer, v_args

grammar = r"""
?start: relation+

relation: "SON" "(" NAME "," NAME ")"
NAME: /[A-Za-z]+/

%ignore /[ \t\f\r\n]+/
"""

class ToDot(Transformer):
    def start(self, rels):
        edges = "\n ".join(rels)
        print(f"digraph{{\n {edges}\n}}")
        return f"digraph{{\n {edges}\n}}"

    def relation(self, items):
        return f"{items[0]} -> {items[1]}"

# cria o parser LALR com o transformer
parser = Lark(grammar, parser="lalr", transformer=ToDot())

# ---- Leitura do arquivo ----
with open("sons.txt") as fp:
    contents = fp.read()

# ---- Executa o parse ----
parser.parse(contents)
