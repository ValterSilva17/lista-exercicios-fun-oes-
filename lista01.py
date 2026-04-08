def valida_string(texto, minimo=1, maximo=100):
    tamanho = len(texto)
    
  
    if tamanho >= minimo and tamanho <= maximo:
        return True
    else:
        return False

print(valida_string("Python"))           # True (Tamanho 6, entre 1 e 100)
print(valida_string("Oi", minimo=5))     # False (Tamanho 2, menor que o mínimo 5)
print(valida_string("Ebac", maximo=3))   # False (Tamanho 4, maior que o máximo 3)