#Clase Usuario
class Usuario:
    # Funcion que muestra nombre
    def mostrar_nombre(self, in_nombre):
        out_nombre = in_nombre
        return out_nombre
    # Funcion que muestra el apellido paterno
    def mostrar_app(self, in_app):
        """ Almacena variables de entrada hacia la salida """
        out_app = in_app
        return out_app
    # Funcion que muestra edad 
    def mostrar_edad(self, in_edad):
        out_edad = in_edad
        return out_edad
    
    Carlos = Usuario()
    Antonio = Usuario()
    

print(Carlos.mostrar_nombre(in_nombre = "Carlos"))
print(Antonio.mostrar_nombre(in_nombre = "Antonio"))
