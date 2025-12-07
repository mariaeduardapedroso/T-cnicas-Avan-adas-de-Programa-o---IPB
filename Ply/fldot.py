tokens = ('NAME','OPAR','CPAR','DOTS','COM','OPT','ALL','ONEF','MOREF')

literals = ",()"

t_OPAR  = r'\('
t_CPAR  = r'\)'
t_DOTS = r':'
t_COM = r'\,'

t_ignore =" \t\n"

def t_ALL(t):
    r'all'
    return t

def t_ONEF(t):
    r'one\-of'
    return t

def t_MOREF(t):
    r'more\-of'
    return t

def t_OPT(t):
    r'opt'
    return t

def t_NAME(t):
    r'[a-zA-Z0-9]+'
    return t

def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)

import ply.lex as lex
lexer=lex.lex()

#regras de parser

def p_def_progs(t):
    '''progs : prog progs
             | prog'''


def p_def_prog(t):
    'prog : simb DOTS oper OPAR list CPAR'
    if (t[3]== 'one-of'):
        print ("node [shape=box, style=filled]")
    elif (t[3] == 'more-of'):
        print ("node [shape=box, style=dashed]")    
    else: print ("node [shape=box]")
    for n in t[5]:
        if (n[0] == '?'):
            print (t[1], "->",n[1:])
            print (" [arrowhead=odot]")
        else: 
            print (t[1],"->",n)
            print (" [arrowhead=dot]")    

def p_def_oper(t):
    '''oper : ALL
            | ONEF
            | MOREF'''
    t[0] = t[1]        

def p_def_list(t):
    '''list : comp
            | list COM comp'''
    if (len(t) == 2): 
        t[0]=[t[1]]
    elif (len(t) == 4):
        t[0] = t[1] + [t[3]]
                
def p_def_comp(t):
    '''comp : NAME
            | OPT OPAR NAME CPAR'''
    if (len(t) == 2): 
        t[0]=t[1]
    elif (len(t) == 5):
        t[0] = "?" + t[3]

def p_def_simb(t):
    'simb : NAME'
    t[0] = t[1]

def p_error(t):
    print("Syntax error at '%s'" % t.value)

import ply.yacc as yacc
parser=yacc.yacc()

import sys
if len(sys.argv) < 2 :
    sys.exit("Usage: %s <filename>" % sys.argv[0])
fp = open(sys.argv[1])
contents=fp.read()
print("Digraph{")
result=parser.parse(contents)
print("}")