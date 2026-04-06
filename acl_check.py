acl = input("Introduzca el número de ACL IPv4: ")


if acl.isdigit():
    n = int(acl)
    
    if (n >= 1 and n <= 99) or (n >= 1300 and n <= 1999):
        print(f"La ACL {n} es una ACL Estándar.")
    elif (n >= 100 and n <= 199) or (n >= 2000 and n <= 2699):
        print(f"La ACL {n} es una ACL Extendida.")
    else:
        print(f"El número {n} no corresponde a una lista de acceso conocida.")
else:
    print("Error: Por favor introduzca un número válido.")
