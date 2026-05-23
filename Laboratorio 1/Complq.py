TT_BIN  = "BIN"
TT_OCT  = "OCT"
TT_HEX  = "HEX"
TT_ID   = "ID"
TT_NUM  = "NUM"
TT_EOF  = "EOF"

Simbolos = set("+-*/=();")


def minusculas(c):
    if c is None:
        return False
    return 'a' <= c <= 'z'

def mayusculas(c):
    if c is None:
        return False
    return 'A' <= c <= 'F'

def digitos(c):
    if c is None:
        return False
    return '0' <= c <= '9'

def InicioId(c):
    if c is None:
        return False
    return ('A' <= c <= 'Z') or ('a' <= c <= 'z')

def continuacionId(c):
    if c is None:
        return False
    return InicioId(c) or ('0' <= c <= '9')

def binario(s):
    if s == "":
        return False
    for c in s:
        if c != '0' and c != '1':
            return False
    return True

def octal(s):
    if s == "0":
        return True
    if s == "":
        return False
    if not('1'<= s[0]<='7'):
        return False
    for c in s[1:]:
        if not('0' <= c <= '7'):
            return False
    return True

def hexadecimal(s):
    if s == "0":
        return True
    if s == "":
        return False
    primero = s[0]
    if not(('1' <= primero <= '9') or ('A' <= primero <= 'F')):
        return False
    for c in s[1:]:
        if not(('0' <= c <= '9') or ('A' <= c <= 'F')):
            return False
    return True

class Tokenizar:
    def __init__(self,linea):
        self.linea = linea
        self.i = 0 #indice del caracter actual
        self.n = len(linea) #longitud de la linea

    def actual(self):
        if self.i >= self.n:
            return None #indica que se ha llegado al final de la linea
        return self.linea[self.i] #devuelve el caracter actual
        
    def avanzar(self):
            self.i += 1 #avanza al siguiente caracter

    def token(self):
        tokens = []
        while True:
            c = self.actual()
            if c is None:
                tokens.append((TT_EOF, None)) #significa que no hay tokens para leer
                return tokens
            
            if c.isspace():
                self.avanzar() #ignora espacios en blanco
                continue

            if c in Simbolos:
                tokens.append((c, c)) #agrega el simbolo como token
                self.avanzar()
                continue

            if InicioId(c):
                inicio = self.i
                self.avanzar()
                while True:
                    c2 = self.actual()
                    if c2 is not None and continuacionId(c2):
                        self.avanzar() 
                    else:
                        break

                lexema = self.linea[inicio:self.i]#crea el lexema a partir del inicio hasta el indice actual
                if lexema == "Bin":
                    tokens.append((TT_BIN, lexema))
                elif lexema == "Oct":
                    tokens.append((TT_OCT, lexema))
                elif lexema == "Hex":
                    tokens.append((TT_HEX, lexema))
                else:
                    tokens.append((TT_ID, lexema))
                continue

                #veificar que sea un numero
            if ('0' <= c <= '9') or ('A' <= c <= 'F'):
                inicio = self.i
                self.avanzar()
                while True:
                    c2 = self.actual()
                    if c2 is not None and (('0' <= c2 <= '9') or ('A' <= c2 <= 'F')):
                        self.avanzar()
                    else:
                        break

                lexema = self.linea[inicio:self.i]
                tokens.append((TT_NUM, lexema))
                continue

class Analizador:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0 #posicion del token actual
        self.simbolo = {}#diccionario para almacenar los simbolos y sus valores

    def actual(self):
        return self.tokens[self.i] #devuelve el token actual
        
    def analizar(self,tipo):
        t, lexema = self.actual()
        if t != tipo:
            raise Exception(f"Error de sintaxis: se esperaba {tipo} pero se encontró {t}")
        self.i += 1 #avanza al siguiente token
        return lexema #devuelve el lexema del token analizado
        
    def tipo(self):
            t, lexema = self.actual()
            if t in (TT_BIN, TT_OCT, TT_HEX):
                self.i += 1
                return t
            else:
                raise Exception(f"Error de sintaxis: se esperaba un tipo pero se encontró {t}")
            
    def declaracion(self):
            tipo = self.tipo()
            nombre = self.analizar(TT_ID)
            self.analizar('=')
            t, lexema = self.actual()
            if t == TT_NUM:
                valor = self.analizar(TT_NUM)
            elif t == TT_ID:
                valor = self.analizar(TT_ID)
            else:
                raise Exception(f"Error de sintaxis: se esperaba un valor pero se encontró {t}")
            self.analizar(';')

            if tipo == TT_BIN and not binario(valor):
                raise Exception(f"Error de sintaxis: valor {valor} no es un numero binario valido")
            if tipo == TT_OCT and not octal(valor):
                raise Exception(f"Error de sintaxis: valor {valor} no es un numero octal valido")
            if tipo == TT_HEX and not hexadecimal(valor):
                raise Exception(f"Error de sintaxis: valor {valor} no es un numero hexadecimal valido")
            
            self.simbolo[nombre] = tipo# almacena el tipo del simbolo

    def declaraciones(self):
            while self.actual()[0] in (TT_BIN, TT_OCT, TT_HEX):
                self.declaracion() #declara automaticamente mientras haya tipos de datos

        #inicia las declaraciones de como se va ordenar las sumas restas multiplicaciones y divisiones
        #Siempre el ultimo es el que mayor prioridad tiene
    def factor(self):
            t, lexema = self.actual()

            if t == "(":
                self.analizar('(')
                valor = self.expresion()
                self.analizar(')')
                return
            
            if t == TT_ID:
                nombre = self.analizar(TT_ID)
                if nombre not in self.simbolo:
                    raise Exception(f"Error de sintaxis: simbolo {nombre} no declarado")
                return
            
            if t == TT_NUM:
                self.analizar(TT_NUM)
                return
            
            raise Exception(f"Error de sintaxis: se esperaba un factor pero se encontró {t}")
        
    def termino(self):
            self.factor()
            while self.actual()[0] in ('*', '/'): #si detecta un simbolo de multiplicacion o division continua analizando el siguiente factor
                self.i +=1
                self.factor() #analiza el siguiente factor

    def expresion(self):
            self.termino()
            while self.actual()[0] in ('+', '-'): #si detecta un simbolo de suma o resta continua analizando el siguiente termino
                self.i += 1
                self.termino() #analiza el siguiente termino

    def asignacion(self):
            self.declaraciones() #primero analiza las declaraciones
            self.expresion() #luego analiza la expresion de asignacion
            if self.actual()[0] != TT_EOF:
                t, lexema = self.actual()
                raise Exception(f"Error de sintaxis: se esperaba el fin de la expresion pero se encontró {t}")
            
def analizadorTexto(texto):
    lexema = Tokenizar(texto)
    tokens = lexema.token() #tokeniza el texto de entrada
    analizador = Analizador(tokens)
    analizador.asignacion() #inicia el analisis de la asignacion
    return "aceptada" #si no se lanza ninguna excepcion, la expresion es aceptada

def main():
    documento = "C:\\Users\\bronc\\OneDrive - Universidad Rafael Landivar\\Documentos\\Clases de la u\\5to semestre\\Compilacion\\Tarea\\Laboratorio 1\\pruebas\\prueba1.txt"
    try:
        f = open(documento, 'r')
        texto = f.read() #lee el contenido del archivo
        f.close()
    except:
        print(f"Error al abrir el archivo {documento}")
        return
    
    try:
        print(analizadorTexto(texto))
    except Exception as e:
        print(e)  

if __name__ == "__main__":
    main()


