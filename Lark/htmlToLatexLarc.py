
from lark import Lark, Transformer

# -----------------------------
# 1. Lark Grammar
# -----------------------------
latex_grammar = r"""
    ?start: content+

    ?content: bold
            | italic
            | section
            | text

    bold: "\\textbf{" content+ "}"
    italic: "\\textit{" content+ "}"
    section: "\\section{" content+ "}"

    // any text that is not a command or braces
    text: /[^\\{}]+/

    %ignore /[ \t\f\r]+/
"""

# -----------------------------
# 2. Transformer Definition
# -----------------------------
class LatexToHTML(Transformer):
    def bold(self, items):
        return f"<strong>{''.join(items)}</strong>"

    def italic(self, items):
        return f"<em>{''.join(items)}</em>"

    def section(self, items):
        return f"<h2>{''.join(items)}</h2>"

    def text(self, items):
        return items[0]

    def content(self, items):
        return ''.join(items)

    def start(self, items):
        return ''.join(items)


# -----------------------------
# 3. Example Input
# -----------------------------
input_text = r"""
\section{Title}
\section{Madu}
This is a \textbf{very} important \textit{exercise}.
This is a \textbf{very} important \textit{exercise}.
Oi
\section{Madu}
\textbf{Hello}
"""

# -----------------------------
# 4. Parsing + Transformation
# -----------------------------
parser = Lark(latex_grammar, parser="lalr")
tree = parser.parse(input_text)

html_output = LatexToHTML().transform(tree)

# -----------------------------
# 5. Output
# -----------------------------
print("=== HTML OUTPUT ===")
print(html_output)



