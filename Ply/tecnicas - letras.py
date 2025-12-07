import ply.lex as lex

tokens = ('LETRA_A', 'LETRA_E', 'LETRA_I', 'LETRA_O', 'LETRA_U',)

def t_LETRA_A(t):
    r'[aA]+'
    print ("aitz", end="")

def t_LETRA_E(t):
    r'[eE]+'
    print ("ender", end="")

def t_LETRA_I(t):
    r'[iI]+'
    print ("inix", end="")

def t_LETRA_O(t):
    r'[oO]+'
    print ("over", end="")

def t_LETRA_U(t):
    r'[uU]+'
    print ("ufux", end="")

def t_RESTO (t):
    r'.|\n'
    pass

def t_error(t):
        print("Illegal character '%s'" % t.value[0])
        t.lexer.skip(1)

lexer=lex.lex()

import sys
if len(sys.argv) < 2 :
    # sys.exit("Usage: tecnicas - lexico.txt <filename>")
    sys.exit("Usage: %s <filename>" % sys.argv[0])
# fp = open("tecnicas - lexico.txt")
fp = open(sys.argv[1])
contents=fp.read()
lexer.input(contents)

for token in lexer:
    pass