from lark import Lark, Transformer, v_args

grammar = r"""
?start: begin relations end

begin:                        -> begin
end:                          -> end

relations: relation*
relation: "SON" "(" NAME "," NAME ")"   -> relation

%import common.CNAME -> NAME
%import common.WS
%ignore WS
"""

class TreeToGraph(Transformer):
    def begin(self, _):
        print("Digraph{")

    def end(self, _):
        print("}")

    @v_args(inline=True)
    def relation(self, name1, name2):
        print(f"{name1} -> {name2}")

# cria o parser LALR com o transformer
parser = Lark(grammar, parser="lalr", transformer=TreeToGraph())

# ---- Leitura do arquivo ----
with open("sons.txt") as fp:
    contents = fp.read()

# ---- Executa o parse ----
parser.parse(contents)
