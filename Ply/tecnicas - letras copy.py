import ply.lex as lex

tokens = ('LETRA_PAL',)

def t_LETRA_PAL(t):
    r'maria'
    t.lexer.count += 1
    print(t.value, t.lexer.count, end=" ")
    return t

def t_error(t):
    print(t.value, end = " ")
    t.lexer.skip(1)

def t_Resto(t):
    r'.|\n'
    print(t.value, end = " ")
    pass

lexer = lex.lex()
lexer.count = 0 
lexer.input("maria maria um sonho uma certa magia")

for token in lexer:
    pass

print("\nTotal:", lexer.count)


##SEGUNDO
# import ply.lex as lex

# tokens = ('LETRA_PAL',)

# def t_LETRA_PAL(t):
#     r'maria'
#     t.lexer.count += 1
#     print(t.value, t.lexer.count, end=" ")
#     return t

# def t_error(t):
#     t.lexer.skip(1)

# lexer = lex.lex()
# lexer.count = 0 
# lexer.input("maria maria um sonho uma certa magia")

# for token in lexer:
#     pass

# print("\nTotal:", lexer.count)

