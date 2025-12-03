import os

print('*'*100)
print('*'*45 + 'FORMULARIO' + '*'*45)
print('*'*100)

Nombre = input('Introduce tu nombre: ').title()
Apellido = input('Introduce tu apellido: ').capitalize()
edad = int(input('Intoduce tu edad: '))
correo = input('Introduce tu correo: ').lower()
telefono = input('Introduce tu teléfono: ')

os.system('cls')    #se usa para lampiar la pantalla

print('Nombre: '+ Nombre)
print('Apellido: '+ Apellido)
print('Tengo '+ str(edad) + ' años')
print('correo: '+ correo)
print('teléfono: '+ telefono)

with open('registro_alumnos.txt', 'a') as archivo:
    archivo.write(f'{Nombre},{Apellido},{edad},{correo},{telefono}\n')    

print('*'*100)
print(f'Alumno {Nombre} registrado con éxito.')