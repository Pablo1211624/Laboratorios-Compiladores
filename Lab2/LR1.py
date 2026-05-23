import ply.lex as lex
import ply.yacc as yacc

tokens = ('A_token','B_token')

t_A_token = r'a'
t_B_token = r'b'

t_ignore = ' \t\n'

def t_error(t):
    print("Caracter no valido:",t.value[0])
    t.lexer.skip(1)

lexer = lex.lex()

def p_S(p):
    'S : A'
    print("Cadena válida")

def p_A_bB(p):
    'A : b_token B'
    pass

def p_A_aC(p):
    'A : a_token C'
    pass

def p_B_aD(p):
    'B : a_token D'
    pass

def p_B_bA(p):
    'B : b_token A'
    pass 

def p_B_VACIO(P):
    'B :'
    pass

def p_D_aB(p):
    'D : a_token B'
    pass

def p_D_bC(p):
    'D : b_token C'
    pass

def p_C_aA(p):
    'C : a_token A'
    pass 

def p_C_bD(p):
    'C : b_token D'
    pass 

def p_a_token(p):
    'a_token : A_token'
    p[0] = 'a'

def p_b_token(p):
    'b_token : B_token'
    p[0] = 'b'

def p_error(p):
    print("Cadena invalida")

parser = yacc.yacc()

if __name__ == "__main__":

    while True:
        s = input("Ingrese cadena: ")

        if s.strip().lower() == "salir":
            print("Programa terminado")
            break

        if not all(c in ['a','b'] for c in s):
            print("Solo se permiten 'a' y 'b'")
            continue

        lexer.input(s)
        parser.parse(s, lexer = lexer)