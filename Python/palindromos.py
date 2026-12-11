def verificar_palavra(palavra):
    if len(palavra) < 3:
        return "?"
    elif palavra == palavra[::-1]:
        return "S"
    else:
        return "N"


print(verificar_palavra("AMA"))    
print(verificar_palavra("ANA"))    
print(verificar_palavra("AAA"))    
print(verificar_palavra("NATAN")) 
print(verificar_palavra("CASA"))   
print(verificar_palavra("AB"))     