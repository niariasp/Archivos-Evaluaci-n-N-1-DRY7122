ACL = int(input("Ingrese el numero de su ACL ipv4: "))

if ACL >= 1 and ACL <=99:
    print("Su ACL es estandar")
elif ACL >= 100 and ACL <= 199:
    print("Su ACL es extendida")
else:
    print("El numero no corresponde a una ACL IPV4")