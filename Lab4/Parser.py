import ply.yacc as yacc

from Lexico import *


syntax_errors = []


precedence = (
    ("nonassoc", "IFX"),
    ("nonassoc", "ELSE"),

    ("left", "OR"),
    ("left", "AND"),
    ("right", "NOT"),

    ("nonassoc", "MENOR", "MAYOR", "MENOR_IGUAL", "MAYOR_IGUAL", "IGUAL_IGUAL", "NOT_IGUAL"),

    ("left", "SUMA", "RESTA"),
    ("left", "MULTIPLICACION", "DIVISION"),
    ("right", "UMINUS"),
)


def p_program(p):
    """
    program : stmt_list
    """
    p[0] = ("program", p[1])


def p_stmt_list_multiple(p):
    """
    stmt_list : stmt_list stmt
    """
    if p[2] is None:
        p[0] = p[1]
    else:
        p[0] = p[1] + [p[2]]


def p_stmt_list_single(p):
    """
    stmt_list : stmt
    """
    if p[1] is None:
        p[0] = []
    else:
        p[0] = [p[1]]


def p_stmt_assign(p):
    """
    stmt : ID IGUAL expr PUNTO_COMA
    """
    p[0] = ("assign", p[1], p[3])


def p_stmt_block(p):
    """
    stmt : LBRACE stmt_list RBRACE
    """
    p[0] = ("block", p[2])


def p_stmt_empty_block(p):
    """
    stmt : LBRACE RBRACE
    """
    p[0] = ("block", [])


def p_stmt_if(p):
    """
    stmt : IF LPAREN bool_expr RPAREN stmt %prec IFX
    """
    p[0] = ("if", p[3], p[5])


def p_stmt_if_else(p):
    """
    stmt : IF LPAREN bool_expr RPAREN stmt ELSE stmt
    """
    p[0] = ("ifelse", p[3], p[5], p[7])


def p_stmt_while(p):
    """
    stmt : WHILE LPAREN bool_expr RPAREN stmt
    """
    p[0] = ("while", p[3], p[5])


def p_stmt_error_semicolon(p):
    """
    stmt : error PUNTO_COMA
    """
    p[0] = None
    parser.errok()


def p_stmt_error_block(p):
    """
    stmt : LBRACE error RBRACE
    """
    p[0] = ("block", [])
    parser.errok()


def p_expr_plus_minus(p):
    """
    expr : expr SUMA term
         | expr RESTA term
    """
    p[0] = ("binop", p[2], p[1], p[3])


def p_expr_term(p):
    """
    expr : term
    """
    p[0] = p[1]


def p_term_times_divide(p):
    """
    term : term MULTIPLICACION factor
         | term DIVISION factor
    """
    p[0] = ("binop", p[2], p[1], p[3])


def p_term_factor(p):
    """
    term : factor
    """
    p[0] = p[1]


def p_factor_number(p):
    """
    factor : NUMERO
    """
    p[0] = ("num", p[1])


def p_factor_id(p):
    """
    factor : ID
    """
    p[0] = ("id", p[1])


def p_factor_group(p):
    """
    factor : LPAREN expr RPAREN
    """
    p[0] = p[2]


def p_factor_unary_minus(p):
    """
    factor : RESTA factor %prec UMINUS
    """
    p[0] = ("uminus", p[2])


def p_bool_or(p):
    """
    bool_expr : bool_expr OR bool_term
    """
    p[0] = ("or", p[1], p[3])


def p_bool_expr_term(p):
    """
    bool_expr : bool_term
    """
    p[0] = p[1]


def p_bool_and(p):
    """
    bool_term : bool_term AND bool_factor
    """
    p[0] = ("and", p[1], p[3])


def p_bool_term_factor(p):
    """
    bool_term : bool_factor
    """
    p[0] = p[1]


def p_bool_not(p):
    """
    bool_factor : NOT bool_factor
    """
    p[0] = ("not", p[2])


def p_bool_group(p):
    """
    bool_factor : LPAREN bool_expr RPAREN
    """
    p[0] = p[2]


def p_bool_true(p):
    """
    bool_factor : TRUE
    """
    p[0] = ("bool", True)


def p_bool_false(p):
    """
    bool_factor : FALSE
    """
    p[0] = ("bool", False)


def p_bool_relation(p):
    """
    bool_factor : expr relop expr
    """
    p[0] = ("relop", p[2], p[1], p[3])


def p_relop(p):
    """
    relop : MENOR
          | MAYOR
          | MENOR_IGUAL
          | MAYOR_IGUAL
          | IGUAL_IGUAL
          | NOT_IGUAL
    """
    p[0] = p[1]


def p_error(p):
    if not p:
        syntax_errors.append("Error sintáctico: fin de archivo inesperado")
        return

    syntax_errors.append(
        f"Error sintáctico cerca de {p.value!r} en línea {p.lineno}"
    )


parser = yacc.yacc()


def reset_parser_errors():
    syntax_errors.clear()


def get_parser_errors():
    return syntax_errors


def parse_source(source):
    reset_parser_errors()
    resetear_errores()
    lexer.lineno = 1
    resultado = parser.parse(source, lexer=lexer)
    return resultado