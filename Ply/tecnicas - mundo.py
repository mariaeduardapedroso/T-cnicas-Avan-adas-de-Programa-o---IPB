import ply.lex as lex
tokens = ('WORD',)

def t_WORD(t):
    r'[a-zA-Z]+'
    t.value = t.value.lower()
    if t.value == t.lexer.target:
        print(f"Found target word: {t.value}")
    return t

t_ignore = " \t\n.,;:!?()[]{}\"'"

def t_error(t):
    print(f"Illegal character '{t.value[0]}'")
    t.lexer.skip(1)

lexer = lex.lex()
lexer.target = input("Enter the word to find: ").lower()

text = open("text.txt", encoding="utf-8").read()
lexer.input(text)

for tok in lexer:
    pass