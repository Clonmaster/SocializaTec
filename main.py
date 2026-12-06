import os
from inicio_sesion import menu_inicio
from feed import menu_feed

ind = 0
nombre_usuario = None
apellido_usuario = None

while True:
    os.system('cls')
    print("\n ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    print(" ░                          SOCIALIZA-TEC                          ░")
    print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    print(" ░                                                                 ░")
    print(" ░                BIENVENIDO A LA RED SOCIAL DEL TEC               ░")
    print(" ░                                                                 ░")
    print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    
    if ind is None:
        break
    
    elif ind !=2 and ind is not None:
        if ind == 1:
            print(f"\n    Usuario {nombre_usuario} {apellido_usuario} registrado correctamente.\n")
        elif ind ==3:
            print("\n     Correo o contraseña incorrectos.")
        elif ind ==4:
            print(f"\n    Sesión Finalizada.\n")
        elif ind ==5:
            print(f"\n    Ya existe una cuenta registrada con ese correo.\n")
        nombre_usuario, apellido_usuario, ind = menu_inicio()
        continue
    
    elif ind == 2:
        ind = menu_feed(nombre_usuario,apellido_usuario)
        continue