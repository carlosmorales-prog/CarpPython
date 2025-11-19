from Usuarios import Usuario
"""
Seccionar todo el codigo (Diferentes Clases)
"""
# Seccion de Varbles
list_usuarios = []
object_usuario = Usuario()

while True:
     print(" Platafora de Usuarios ")
     print(" 1.- Agregar Usuarios ")
     print(" 2.- Eliminar Usuraios ")
     print(" 3.- Actualizar Usuraios  ")
     print(" 4.- Salida ")

     opciones_menu = input("Intuduce una opcion ")


     if int(opciones_menu) == 1:
       print("Agregar Usuarios")
       in_Usuario = input("Introduce el nomber")
       list_usuasarios.append(object_usuario.mostrar_nombre(in_nombre= in_Usuario))
       print(list_usuarios)
     elif int(opciones_menu) == 2:
       print("Eliminar Usuarios")
    
     elif int(opciones_menu) == 3:
       print("Actualizar Usuarios")

     else:
        print("Gracias")       