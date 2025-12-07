#PARTE LEXICA
tokens = (
    'NAME','AGE'
    )
def t_NAME(t):
     r'[a-zA-Z]+'
     return t

def t_AGE(t):
    r'[0-9]+'
    return t

t_ignore = " \t\n"
    
def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)
#PARTE LEXICA

import ply.lex as lex
lexer = lex.lex()

#PARTE SINTATICA
def p_def_def(t):
    'def : students'
    
def p_def_students(t):
    '''students : student 
                | students student'''

def p_def_student(t):
    'student : NAME AGE'
    #PARTE SEMANTICA - A AÇÃO QUE VOCÊ DEVE FAZER COM ISSO
    num =int(t[2])
    if (num>18): print (t[1])
    #PARTE SEMANTICA
      
def p_error(t):
    #PARTE SEMANTICA - A AÇÃO QUE VOCÊ DEVE FAZER COM ISSO
    print("Syntax error at '%s'" % t.value)
    #PARTE SEMANTICA
#PARTE SINTATICA

import ply.yacc as yacc
parser = yacc.yacc()

import sys
if len(sys.argv) < 2 :
    sys.exit("Usage: %s <filename>" % sys.argv[0])
fp = open(sys.argv[1])
contents=fp.read()
result=parser.parse(contents)

##GERA PARSETAB PARA O PYTHON PARA ESSE CASO ESPECIFICO