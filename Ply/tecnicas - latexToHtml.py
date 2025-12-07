# import ply.lex as lex
# import ply.yacc as yacc

# # ----- LÉXICO -----

# tokens = ['TIT', 'CLOSE', 'STRING', 'AUT', 'BEGIN', 'MAKE', 'BABS', 'EABS', 'BSEC', 'END']

# def t_TIT(t):
#     r'\\title\{\}'
#     return t

# def t_ALGO(t):
#     r'\\begin\{document\}'
#     return t

# def t_BEGIN(t):
#     r'\\begin\{document\}'
#     return t

# def t_END(t):
#     r'\\end\{document\}'
#     return t

# def t_MAKE(t):
#     r'\\maketitle'
#     return t

# def t_BABS(t):
#     r'\\begin\{abstract\}'
#     return t

# def t_EABS(t):
#     r'\\and\{abstract\}'
#     return t

# def t_BSEC(t):
#     r'\\section\{'
#     return t

# def t_STRING(t):
#     r'[^\{\}\\]+'
#     return t

# def t_error(t):
#     print(f"Illegal character {t.value[0]!r}")
#     t.lexer.skip(1)

# lexer = lex.lex()

# # ----- SINTÁTICO -----

# def p_def_header(t):
#     'header : BEGIN'
#     print('<!DOCTYPE html> \n')

# def p_def_doc(t):
#     "doc: title author makr abstract sections end"
#     print(t[1])

# def p_def_make(t):
#     'make : MAKE'

# def p_def_title(t):


# def p_def_abstract(t):
#     'abstract : BABS STRING EABS'
#     t[0] = "<h2>Abstract</h2>"+"<p>"+t[2]+"</p>"+"<ol>"

# def p_def_sections(t):
#     '''sections : section
#                  | sections section'''
#     if len(t) == 2:
#         t[0] = t[1] # primeira seção
#     else:
#         t[0] = t[1] + t[2] # concatena seções

# def p_def_section(t):
#     'section : BSEC STRING CLOSE STRING'
#     t[0] = "<h2>" + t[2] + "</h2>" + "<p>" + t[4] + "</p>"

# def p_def_author(t):
#     'author : AUT STRING'
#     t[0] = "<h3>" + t[2] + "</h3>"

# def p_def_title(t):
#     'title : TIT STRING'
#     t[0] = "</h2>" + "</h2>"

# def p_def_END(t):
#     'end : END'
#     t[0] = "</ol>"+"</body>"+"</html>"

# def p_command(p):
#     'command : COMMAND TEXT'
#     cmd = p[1]
#     content = p[2].strip()

#     mapping = {
#         "textbf": lambda x: f"<strong>{x}</strong>",
#         "textit": lambda x: f"<em>{x}</em>",
#         "underline": lambda x: f"<u>{x}</u>"
#     }

#     if cmd in mapping:
#         p[0] = mapping[cmd](content)
#     else:
#         p[0] = content

# def p_error(p):
#     print(f"Erro sintático: token inesperado {p}")

# parser = yacc.yacc()


# # t_ignore = ' \t'

# # def t_error(t):
# #     print(f"Illegal character '{t.value[0]}'")
# #     t.lexer.skip(1)
    
# # lexer = lex.lex()

# # precedence = (('left', '+', '-'),('left', '*', '/'))

# # def p_expression_binop(p):
# #     '''expression : expression '+' expression
# #                   | expression '-' expression
# #                   | expression '*' expression
# #                   | expression '/' expression'''
# #     if p[2] == '+': p[0] = p[1] + p[3]
# #     elif p[2] == '-': p[0] = p[1] - p[3]
# #     elif p[2] == '*': p[0] = p[1] * p[3]
# #     elif p[2] == '/': p[0] = p[1] / p[3]

# # def p_expression_group(p):
# #     'expression : "(" expression ")"'
# #     p[0] = p[2]

# # def p_expression_number(p):
# #     'expression : NUMBER'
# #     p[0] = p[1]

# # def p_error(p):
# #     print("Syntax error!")

# parser = yacc.yacc()










tokens = (
    'TIT','CLOSE','STRING','AUT','BEGIN','MAKE','BABS','EABS','BSEC','END'
)

def t_TIT(t):
     r'\\title\{'
     return t

def t_AUT(t):
    r'\\author\{'
    return t

def t_CLOSE(t):
    r'}'
    return t

def t_BEGIN(t):
    r'\\begin\{document\}'
    return t

def t_END(t):
    r'\\end\{document\}'
    return t

def t_MAKE(t):
    r'\\maketitle'
    return t

def t_BABS(t):
    r'\\begin\{abstract\}'
    return t

def t_EABS(t):
    r'\\end\{abstract\}'
    return t

def t_BSEC(t):
    r'\\section\{'
    return t

def t_STRING(t):
    r'[^\{\}\\]+'
    return t


# Ignored characters
t_ignore = " \t\n"
    
def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)
    
# Build the lexer
import ply.lex as lex
lexer = lex.lex()

# Parsing rules


def p_def_progLatex(t):
    'progLatex : header doc'
    

def p_def_header(t):
    'header : BEGIN'
    print("<!DOCTYPE html>\n<html lang=\"pt-br\">\n<meta charset=\"utf-8\">\n<body>")


def p_def_doc(t):
    'doc : title author make abstract sections end' 
    print (t[1],"\n",t[2],"\n",t[4],"\n",t[5],"\n",t[6])

def p_def_title(t):
    'title : TIT STRING CLOSE'
    t[0] = "<h1>"+t[2]+"</h1>"

def p_def_author(t):
    'author : AUT STRING CLOSE'
    t[0] = "<h2>"+t[2]+"</h2>"

def p_def_make(t):
    'make : MAKE'

def p_def_abstract(t):
    'abstract : BABS STRING EABS'
    t[0] = "<h2>Abstract</h2>"+"<p>"+t[2]+"</p>"+"<ol>"

def p_def_sections(t):
    '''sections : sections section
                | section'''
    if (len(t)==2):
        t[0]=t[1]
    elif (len(t)==3):
        t[0] = t[1]+t[2]

def p_def_section(t):
    'section : BSEC STRING CLOSE STRING'
    t[0] = "<li><h2>"+t[2]+"</h2><p>"+t[4]+"</p>"+"</li>"


def p_def_END(t):
    'end : END'
    t[0] = "</ol>"+"</body>"+"</html>"

def p_error(t):
    print("Syntax error at '%s'" % t.value[0])



import ply.yacc as yacc
parser = yacc.yacc()

import sys
if len(sys.argv) < 2 :
    sys.exit("Usage: %s <filename>" % sys.argv[0])
fp = open(sys.argv[1])
contents=fp.read()
result=parser.parse(contents)



































# #!/usr/bin/env python3
# """
# latex_to_html.py

# Simple refactor to convert a subset of LaTeX into HTML.

# Supported:
# - \begin{document} ... \end{document}
# - \title{X}, \author{X}
# - \begin{abstract} ... \end{abstract}
# - \section{X}
# - Plain paragraphs (Y)

# Usage:
#     python latex_to_html.py input.tex > output.html
# Or call latex_to_html(latex_string) to get HTML string.
# """
# import re
# import sys
# import html as html_lib
# from typing import Optional, Tuple, List


# def _extract_braced_content(text: str, brace_start: int) -> Tuple[str, int]:
#     """Given index of '{' return (content, index_after_closing_brace)."""
#     if brace_start >= len(text) or text[brace_start] != "{":
#         raise ValueError("brace_start must point to '{'")
#     depth = 0
#     i = brace_start
#     while i < len(text):
#         if text[i] == "{":
#             depth += 1
#         elif text[i] == "}":
#             depth -= 1
#             if depth == 0:
#                 # return inner content and index after closing brace
#                 return text[brace_start + 1 : i], i + 1
#         i += 1
#     raise ValueError("Unbalanced braces")


# def extract_command(cmd: str, text: str) -> Optional[str]:
#     """Find the first \cmd{...} and return the inner content, or None."""
#     pattern = rf"\\{re.escape(cmd)}\s*{{"
#     m = re.search(pattern, text)
#     if not m:
#         return None
#     brace_idx = m.end() - 1  # index of '{'
#     content, _ = _extract_braced_content(text, brace_idx)
#     return content.strip()


# def extract_environment(env: str, text: str) -> Optional[str]:
#     """Extract content of the first \\begin{env}...\\end{env}, non-greedy."""
#     pattern = rf"\\begin\s*{{{re.escape(env)}}}(.*?)\\end\s*{{{re.escape(env)}}}"
#     m = re.search(pattern, text, flags=re.DOTALL)
#     if not m:
#         return None
#     return m.group(1).strip()


# def _split_paragraphs(text: str) -> List[str]:
#     """Split a block of text into paragraphs (separated by blank lines)."""
#     parts = re.split(r"\n\s*\n+", text.strip())
#     paragraphs = [p.strip() for p in parts if p.strip()]
#     return paragraphs


# def _escape_and_inline(text: str) -> str:
#     """Escape HTML and collapse internal newlines into spaces."""
#     escaped = html_lib.escape(text)
#     collapsed = re.sub(r"\s*\n\s*", " ", escaped)
#     return collapsed


# def _render_paragraphs(text: str) -> str:
#     paras = _split_paragraphs(text)
#     return "".join(f"<p>{_escape_and_inline(p)}</p>\n" for p in paras)


# def latex_to_html(latex: str) -> str:
#     """Convert supported LaTeX into a minimal HTML document."""
#     # Normalize newlines
#     latex = latex.replace("\r\n", "\n").replace("\r", "\n")

#     # Find document boundaries
#     doc_match = re.search(r"\\begin\s*{document}", latex)
#     if not doc_match:
#         raise ValueError("No \\begin{document} found")
#     begin_idx = doc_match.end()
#     end_match = re.search(r"\\end\s*{document}", latex)
#     if not end_match:
#         raise ValueError("No \\end{document} found")
#     end_idx = end_match.start()

#     preamble = latex[: doc_match.start()]
#     body = latex[begin_idx:end_idx].strip()

#     title = extract_command("title", preamble) or ""
#     author = extract_command("author", preamble) or ""

#     # Extract abstract if present
#     abstract = extract_environment("abstract", body)
#     # Remove the abstract environment from body text if present
#     if abstract is not None:
#         body = re.sub(
#             rf"\\begin\s*{{abstract}}.*?\\end\s*{{abstract}}", "", body, flags=re.DOTALL
#         ).strip()

#     # Parse sections
#     sections: List[Tuple[str, str]] = []
#     pos = 0
#     while True:
#         m = re.search(r"\\section\s*{", body[pos:])
#         if not m:
#             break
#         start = pos + m.start()
#         brace_idx = pos + m.end() - 1
#         sec_title, after_title_idx = _extract_braced_content(body, brace_idx)
#         content_start = after_title_idx
#         # find next section
#         m2 = re.search(r"\\section\s*{", body[content_start:])
#         if m2:
#             content_end = content_start + m2.start()
#         else:
#             content_end = len(body)
#         sec_content = body[content_start:content_end].strip()
#         sections.append((sec_title.strip(), sec_content))
#         pos = content_end

#     # Remaining top-level content (outside sections)
#     top_content = body[: pos].strip() if sections else body.strip()
#     # If we parsed sections, ensure top_content excludes all section content
#     if sections and body.startswith(top_content):
#         # top_content already correct
#         pass

#     # Build HTML
#     head_title = html_lib.escape(title) if title else "Document"
#     html_parts = [
#         "<!doctype html>",
#         "<html lang=\"en\">",
#         "<head>",
#         f"<meta charset=\"utf-8\">",
#         f"<title>{head_title}</title>",
#         "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">",
#         "<style>",
#         "body{font-family:Arial,Helvetica,sans-serif;line-height:1.5;padding:1rem;}",
#         ".author{color:#555;margin-top:-0.5rem;margin-bottom:1rem}",
#         ".abstract{background:#f9f9f9;border-left:4px solid #ddd;padding:0.5rem 1rem;margin:1rem 0}",
#         "</style>",
#         "</head>",
#         "<body>",
#     ]

#     if title:
#         html_parts.append(f"<h1>{html_lib.escape(title)}</h1>")
#     if author:
#         html_parts.append(f"<p class=\"author\">{html_lib.escape(author)}</p>")

#     if abstract:
#         html_parts.append('<div class="abstract">')
#         html_parts.append("<h2>Abstract</h2>")
#         html_parts.append(_render_paragraphs(abstract))
#         html_parts.append("</div>")

#     if top_content:
#         html_parts.append(_render_paragraphs(top_content))

#     for sec_title, sec_content in sections:
#         html_parts.append(f"<h2>{html_lib.escape(sec_title)}</h2>")
#         if sec_content:
#             html_parts.append(_render_paragraphs(sec_content))

#     html_parts.append("</body>")
#     html_parts.append("</html>")

#     return "\n".join(html_parts)


# def main(argv):
#     if len(argv) < 2:
#         print("Usage: python latex_to_html.py input.tex", file=sys.stderr)
#         sys.exit(2)
#     path = argv[1]
#     with open(path, "r", encoding="utf-8") as f:
#         tex = f.read()
#     html_out = latex_to_html(tex)
#     print(html_out)


# if __name__ == "__main__":
#     main(sys.argv)
