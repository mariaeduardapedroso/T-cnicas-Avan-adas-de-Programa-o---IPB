#SEGUNDO
import ply.lex as lex

tokens = ('LETRA_PRODUTOS', 'LETRA_COMPONENTES', 'LETRA_ALL', 'LETRA_ONE_OF', 'LETRA_MORE_OF')

def t_LETRA_PRODUTOS(t):
    r':'
    t.lexer.produtos += 1
    print(t.value, t.lexer.produtos, end=" ")
    return t

def t_LETRA_COMPONENTES(t):
    r'opt'
    t.lexer.contar_componentes += 1
    print(t.value, t.lexer.contar_componentes, end=" ")
    return t

def t_LETRA_ALL(t):
    r'all'
    t.lexer.contar_all += 1
    print(t.value, t.lexer.contar_all, end=" ")
    return t

def t_LETRA_ONE_OF(t):
    r'one-of'
    t.lexer.contar_one_of += 1
    print(t.value, t.lexer.contar_one_of, end=" ")
    return t

def t_LETRA_MORE_OF(t):
    r'more-of'
    t.lexer.contar_more_of += 1
    print(t.value, t.lexer.contar_more_of, end=" ")
    return t
def t_error(t):
    t.lexer.skip(1)

lexer = lex.lex()
lexer.produtos = 0 
lexer.contar_all = 0
lexer.contar_one_of = 0
lexer.contar_more_of = 0
lexer.contar_componentes = 0
lexer.input("""Bicycle : all(Frame, Gear , opt (Accessory) )
                Gear : one-of(18 , 24 )
                Accessory: more-of(light, bell )
                Frame : one-of(small, medium , big )""")

for token in lexer:
    pass

print("\nTotal numeros de produçao:", lexer.produtos)
print("\nTotal numeros de componetes:", lexer.contar_componentes)
print("\nTotal numeros de all:", lexer.contar_all)
print("\nTotal numeros de one-of:", lexer.contar_one_of)
print("\nTotal numeros de more-of:", lexer.contar_more_of)

