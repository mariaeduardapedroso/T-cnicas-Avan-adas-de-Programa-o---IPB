
from lark import Lark, Transformer


grammar = r"""
    start: student+

    student: NAME INT grades

    grades: "(" INT ("," INT)* ")"

    NAME: /[A-Za-z]+/
    INT: /[0-9]+/

    %import common.WS
    %ignore WS
"""

class GradeTransformer(Transformer):
    def INT(self, token):
        return int(token)

    def NAME(self, token):
        return str(token)

    def grades(self, items):
        return items

    def student(self, items):
        name = items[0]
        age = items[1]
        grades = items[2]
        avg = sum(grades) / len(grades)
        return (name, age, grades, avg)

    def start(self, items):
        return items



parser = Lark(grammar, parser="lalr", transformer=GradeTransformer())


text = """
Joao 18 (12,13,10,10)
Ana 23 (10,10,10,10)
Maria 20 (18,18,18,17)
"""


students = parser.parse(text)


for name, age, grades, avg in students:
    print(f"{name:6} (age {age}) : grades = {grades} -> avg = {avg:.2f}")

best = max(students, key=lambda s: s[3])
print(f"\nTop student: {best[0]} with average {best[3]:.2f}")

