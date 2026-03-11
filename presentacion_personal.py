print("==GENERADOR DE PRESENTACION PERSONAL==\n")

print('Bienvenido al generador de presentacion personal, a continuacion le pediremos sus datos')

intro = "Introduzca su"

#Pidiendo datos
nombre = input(f"{intro} nombre: ").strip().title()
if not nombre:
    print ("El nombre no puede estar vacio")
    exit()
if any(caracter.isdigit() for caracter in nombre):
    print("El nombre no debe contener numeros")
    exit()
    
try:    
    edad_str = input(f"{intro} edad: ")
    if not edad_str:
        print("La edad no puede estar vacia")
        exit()
        
    edad = int(edad_str)
    
    if edad <= 0:
        print("La edad no puede ser menor o igual a 0")
        exit()
        
except ValueError:
    print("Escriba solo su edad en numeros")
    exit()
    
ciudad = input(f"{intro} ciudad de residencia: ").strip().title()
if not ciudad:
    print("La ciudad no puede estar vacia")
    exit()    
        
profesion = input(f"{intro} profesion: ").strip()
if not profesion:
    print("La profesion no puede estar vacia")
    exit()
if profesion.isnumeric() :
    print("Escriba solo su profesion")
    exit()
    
#Almacenando datos
info_usuario = {
    'nombre' : nombre,
    'edad' : edad,
    'ciudad' : ciudad,
    'profesion' : profesion
}

#Mostrando datos en presentacion
print(f"Saludos, me llamo {info_usuario['nombre']}, me considero una persona amable y abierta a nuevas experiencias, tengo {info_usuario['edad']} años de edad, vivo en la ciudad de {info_usuario['ciudad']} y actualmente me desempeño como {info_usuario['profesion']}.")