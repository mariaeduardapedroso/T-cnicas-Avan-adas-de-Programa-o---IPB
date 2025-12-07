import ply.lex as lex
import ply.yacc as yacc

tokens = ['NUMBER', 'PLUS']

t_PLUS = r'\+'

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

t_ignore = ' \t'

def t_error(t):
    print(f"Illegal character '{t.value[0]}'")
    t.lexer.skip(1)

lexer = lex.lex()

def p_expr_plus(p):
    'expr : expr PLUS term'
    p[0] = p[1] + p[3]

def p_expr_term(p):
    'expr : term'
    p[0] = p[1]

def p_term_number(p):
    'term : NUMBER'
    p[0] = p[1]

def p_error(p):
    print("Syntax error!")

parser = yacc.yacc()

import sys
if len(sys.argv) < 2 :
   sys.exit("Usage: %s <filename>" % sys.argv[0])

fp = open(sys.argv[1])
contents = fp.read()
result = parser.parse(contents)
print("Result:", result)