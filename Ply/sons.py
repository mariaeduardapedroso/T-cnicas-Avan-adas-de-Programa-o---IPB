tokens = (
    'NAME', 'RPAREN', 'LPAREN', 'COMA', 'SON'
)
#literais não retornam nada
literals = "(),"

# Definição dos tokens
def t_SON(t):
    r'SON'
    return t

def t_NAME(t):
    r'[a-zA-Z]+'
    return t

t_LPAREN = r'\('
t_RPAREN = r'\)'
t_COMA = r','
t_ignore = " \t\n"

def t_error(t):
    print("Caractere ilegal '%s'" % t.value[0])
    t.lexer.skip(1)

import ply.lex as lex
lexer = lex.lex()

# ---- Regras de gramática ----
def p_def_def(t):
    'def : begin relations end'

def p_def_begin(t):
    'begin : '
    print("Digraph{")


def p_def_end(t):
    'end : '
    print("}")


def p_def_relations(t):
    '''relations : relation
                 | relations relation'''


def p_def_relation(t):
    #Sintase
    'relation : SON LPAREN NAME COMA NAME RPAREN'
    #semantica
    print(t[3], "->", t[5])


def p_error(t):
    print("Erro de sintaxe em '%s'" % t.value)

import ply.yacc as yacc
parser = yacc.yacc()

# ---- Leitura do arquivo ----
with open("sons.txt") as fp:
    contents = fp.read()

result = parser.parse(contents)
