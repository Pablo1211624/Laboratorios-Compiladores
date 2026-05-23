import ply.lex as lex

palabrasReservadas = {
    "if": "IF",
    "else": "ELSE",
    "while": "WHILE",
    "true": "TRUE",
    "false": "FALSE",
}

tokens = [
    "ID",
    "NUMERO",
    "SUMA",
    "RESTA",
    "MULTIPLICACION",
    "DIVISION",
    "IGUAL",
    "MENOR",
    "MAYOR",
    "MENOR_IGUAL",
    "MAYOR_IGUAL",
    "IGUAL_IGUAL",
    "NOT_IGUAL",
    "AND",
    "OR",
    "NOT",
    "LPAREN",
    "RPAREN",
    "PUNTO_COMA",
    "LBRACE",
    "RBRACE",
] + list(palabrasReservadas.values())

t_IGUAL_IGUAL = r'=='
t_NOT_IGUAL = r'!='
t_MENOR_IGUAL = r'<='
t_MAYOR_IGUAL = r'>='
t_AND = r'&&'
t_OR = r'\|\|'
t_IGUAL = r'='
t_MENOR = r'<'
t_MAYOR = r'>'
t_NOT = r'!'
t_SUMA = r'\+'
t_RESTA = r'-'
t_MULTIPLICACION = r'\*'
t_DIVISION = r'/'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_PUNTO_COMA = r';'
t_LBRACE = r'\{'
t_RBRACE = r'\}'

t_ignore = " \t\r"

def t_COMENTARIO(t):
    r'//.*'
    pass

def t_NUMERO(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_ID(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    t.type = palabrasReservadas.get(t.value, 'ID')
    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

errores = []

def t_error(t):
    print(f"Caracter ilegal '{t.value[0]}' en la línea {t.lexer.lineno}")
    errores.append(f"Caracter ilegal '{t.value[0]}' en la línea {t.lexer.lineno}")
    t.lexer.skip(1)

lexer = lex.lex()

def resetear_errores():
    errores.clear()

def get_errores():
    return errores