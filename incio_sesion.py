import hashlib
import json
import os

ARCHIVO_USUARIOS = "usuarios.json"


def encriptar_contraseña(password: str) -> str:
    """Convierte la contraseña en un hash SHA-256."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def cargar_usuarios() -> dict:
    """Carga los usuarios desde el archivo JSON si existe."""
    if not os.path.exists(ARCHIVO_USUARIOS):
        return {}
    with open(ARCHIVO_USUARIOS, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_usuarios(usuarios: dict) -> None:
    """Guarda los usuarios en el archivo JSON."""
    with open(ARCHIVO_USUARIOS, "w", encoding="utf-8") as archivo:
        json.dump(usuarios, archivo, indent=4, ensure_ascii=False)


def registrar_usuario(usuarios: dict):
    os.system('cls')
    print("\n ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    print(" ░                          SOCIALIZA-TEC                          ░")
    print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    print(" ░                                                                 ░")
    print(" ░                        REGISTRAR USUARIO                        ░")
    print(" ░                                                                 ░")
    print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░\n")
    while True:
        correo = input("     Correo institucional: ").strip().lower()
        if not correo or "@sjuanrio.tecnm.mx" not in correo:
            print("\t\tIngresa un correo válido.\n")
        else:
            break

    if correo in usuarios:
        return None, None, 5

    nombre = input("     Nombre: ").strip()
    apellido = input("     Apellido: ").strip()
    password = input("     Contraseña: ")

    usuarios[correo] = {
        "nombre": nombre,
        "apellido": apellido,
        "password_hash": encriptar_contraseña(password),
    }
    guardar_usuarios(usuarios)
    return nombre, apellido, 1


def iniciar_sesion(usuarios: dict):
    os.system('cls')
    print("\n ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    print(" ░                          SOCIALIZA-TEC                          ░")
    print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    print(" ░                                                                 ░")
    print(" ░                         INICIO DE SESIÓN                        ░")
    print(" ░                                                                 ░")
    print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░\n")
    
    correo = input("     Correo electrónico: ").strip().lower()
    password = input("     Contraseña: ")
    hash_ingresado = encriptar_contraseña(password)

    datos_usuario = usuarios.get(correo)
    if datos_usuario and datos_usuario["password_hash"] == hash_ingresado:
        return datos_usuario['nombre'], datos_usuario['apellido'], 2

    return None,None,3


def menu_inicio():
    usuarios = cargar_usuarios()
    while True:
        print("\n\t1. Registrarse\n\t2. Iniciar sesión\n\t0. Salir")
        opcion = input("\n\t\tElige una opción: ").strip()

        if opcion == "1":
            return registrar_usuario(usuarios)
            
        elif opcion == "2":
            return iniciar_sesion(usuarios)
        elif opcion == "0":
            return None,None,None
        else:
            print("Opción no válida.")
            return None,None,0
                    
            
        
        

