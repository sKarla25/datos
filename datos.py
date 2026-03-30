
contactos = {}
contactos["Ana"] = "0991234567"
contactos["Luis"] = "0987654321"
contactos["Maria"] = "0971112233"

print("Lista de contactos:")
for nombre, numero in contactos.items():
    print(nombre, ":", numero)


buscar = "Luis"
if buscar in contactos:
    print("\nNúmero de", buscar, ":", contactos[buscar])
else:
    print("\nContacto no encontrado")


eliminar = "Ana"
if eliminar in contactos:
    del contactos[eliminar]
    print("\nContacto eliminado:", eliminar)


print("\nContactos actualizados:")
for nombre, numero in contactos.items():
    print(nombre, ":", numero)