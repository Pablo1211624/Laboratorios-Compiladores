from Parser import parse_source, get_parser_errors
from Lexico import get_errores
from pprint import pprint


codigo = """
{
    x = 10;
    y = ;
    z = 20;

    if (x < z) {
        a = 5;
        b = ;
        c = 8;
    }

    while (z > 0) {
        z = z - 1;
    }
}
"""


resultado = parse_source(codigo)

print("========== AST ==========")
pprint(resultado, width=80, sort_dicts=False)

print("\n========== ERRORES LÉXICOS ==========")
errores_lexicos = get_errores()

if errores_lexicos:
    for error in errores_lexicos:
        print(error)
else:
    print("No hay errores léxicos")


print("\n========== ERRORES SINTÁCTICOS ==========")
errores_parser = get_parser_errors()

if errores_parser:
    for error in errores_parser:
        print(error)
else:
    print("No hay errores sintácticos")