import psycopg2
import re

DB_NAME = "tarea1"
DB_USER = "postgres"
DB_PASSWORD = "41820589"
DB_HOST = "localhost"
DB_PORT = "5432"

def conectar():
    return psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )
# Funcion para crear la tabla si no existe en la base de datos
def crear_tabla():
    conn = conectar()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS alumno(
        id SERIAL PRIMARY KEY,
        carnet VARCHAR(15) UNIQUE NOT NULL,
        nombre VARCHAR(100) NOT NULL,
        apellido VARCHAR(100) NOT NULL,
        carrera VARCHAR(150),
        email VARCHAR(150),
        telefono VARCHAR(20),
        fecha_registro DATE DEFAULT CURRENT_DATE
    )
    """)

    conn.commit()
    cur.close()
    conn.close()

#Funcion agregar
def agregar():
    conn = conectar()
    cur = conn.cursor()

    carnet = input("Carnet: ").strip()

    # Validar carnet vacío
    if carnet == "":
        print("El carnet no puede estar vacío.")
        cur.close()
        conn.close()
        return

    # Validar carnet repetido
    cur.execute(
        "SELECT * FROM alumno WHERE carnet=%s",
        (carnet,)
    )
    existe = cur.fetchone()

    if existe:
        print("Ya existe un alumno con ese carnet.")
        cur.close()
        conn.close()
        return

    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()
    carrera = input("Carrera: ").strip()
    email = input("Email: ").strip()
    telefono = input("Telefono: ").strip()

    # Validar obligatorios
    if nombre == "" or apellido == "":
        print("Nombre y apellido son obligatorios.")
        cur.close()
        conn.close()
        return

    # Validación correo con regex
    patron_email = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    if email != "" and not re.match(patron_email, email):
        print("Correo inválido. Ejemplo: ejemplo@gmail.com")
        cur.close()
        conn.close()
        return

    cur.execute("""
        INSERT INTO alumno
        (carnet, nombre, apellido, carrera, email, telefono)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        carnet,
        nombre,
        apellido,
        carrera,
        email,
        telefono
    ))

    conn.commit()
    print("Alumno agregado correctamente.")

    cur.close()
    conn.close()

#Funcion para mostrar los alomnos que posee el sistema
def listar():
    conn = conectar()
    cur = conn.cursor()

    cur.execute("SELECT * FROM alumno")
    datos = cur.fetchall()

    for a in datos:
        print(a)

    cur.close()
    conn.close()

#Funcion para modificar alumnos 
def modificar():
    conn = conectar()
    cur = conn.cursor()

    carnet = input("Ingrese el carnet del alumno a modificar: ")

    
    cur.execute(
        "SELECT * FROM alumno WHERE carnet=%s",
        (carnet,)
    )
    alumno = cur.fetchone()

#validacion de carnet 
    if alumno is None:
        print("No existe ningún alumno con ese carnet.")
        cur.close()
        conn.close()
        return

#Menu para modificar
    while True:
        print("\n--- MODIFICAR ALUMNO ---")
        print("1. Carnet")
        print("2. Nombre")
        print("3. Apellido")
        print("4. Carrera")
        print("5. Email")
        print("6. Telefono")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nuevo = input("Nuevo carnet: ")
            cur.execute(
                "UPDATE alumno SET carnet=%s WHERE carnet=%s",
                (nuevo, carnet)
            )
            conn.commit()
            carnet = nuevo
            print("Carnet modificado.")

        elif opcion == "2":
            nuevo = input("Nuevo nombre: ")
            cur.execute(
                "UPDATE alumno SET nombre=%s WHERE carnet=%s",
                (nuevo, carnet)
            )
            conn.commit()
            print("Nombre modificado.")

        elif opcion == "3":
            nuevo = input("Nuevo apellido: ")
            cur.execute(
                "UPDATE alumno SET apellido=%s WHERE carnet=%s",
                (nuevo, carnet)
            )
            conn.commit()
            print("Apellido modificado.")

        elif opcion == "4":
            nuevo = input("Nueva carrera: ")
            cur.execute(
                "UPDATE alumno SET carrera=%s WHERE carnet=%s",
                (nuevo, carnet)
            )
            conn.commit()
            print("Carrera modificada.")

        elif opcion == "5":
            nuevo = input("Nuevo email: ")
            cur.execute(
                "UPDATE alumno SET email=%s WHERE carnet=%s",
                (nuevo, carnet)
            )
            conn.commit()
            print("Email modificado.")

        elif opcion == "6":
            nuevo = input("Nuevo telefono: ")
            cur.execute(
                "UPDATE alumno SET telefono=%s WHERE carnet=%s",
                (nuevo, carnet)
            )
            conn.commit()
            print("Telefono modificado.")

        elif opcion == "7":
            print("Saliendo del menú modificar...")
            break

        else:
            print("Opción inválida.")

    cur.close()
    conn.close()

    #Funcion para eliminar Alumnos
def eliminar():
    conn = conectar()
    cur = conn.cursor()

    carnet = input("Carnet a eliminar: ")

    cur.execute(
        "DELETE FROM alumno WHERE carnet=%s",
        (carnet,)
    )

    conn.commit()
    print("Alumno eliminado.")

    cur.close()
    conn.close()


# Menu principar de seleccion 
def menu():
    crear_tabla()

    while True:
        print("\n--- CRUD ALUMNOS ---")
        print("1. Agregar alumno")
        print("2. Modificar alumno")
        print("3. Listar alumnos")
        print("4. Eliminar alumno")
        print("5. Salir")

        op = input("Seleccione: ")

        if op == "1":
            agregar()
        elif op == "2":
            modificar()
        elif op == "3":
            listar()
        elif op == "4":
            eliminar()
        elif op == "5":
            break
        else:
            print("Opción inválida")

menu()