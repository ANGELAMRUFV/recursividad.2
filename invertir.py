def invertir(texto):
    if texto =="":
        return ""
    return invertir(texto[1:]) + texto[0]
print(invertir("Hola mundo"))