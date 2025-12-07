import ply.lex as lex

tokens = ('PALAVRA_DATA',)

def t_PALAVRA_DATA(t):
    r'[0-9]{2}/[0-9]{2}/[0-9]{4}'
    dia = t.value[0:2]
    mes = t.value[3:5]
    ano = t.value[6:10]
    print(f"{ano}-{mes}-{dia}", end=" ")
    return t

def t_error(t):
    t.lexer.skip(1)

def t_Resto(t):
    r'.|\n'
    pass

lexer = lex.lex()
lexer.count = 0 
lexer.input("10/10/2010")

for token in lexer:
    pass
