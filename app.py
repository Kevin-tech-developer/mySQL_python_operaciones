import mysql.connector
from prettytable import PrettyTable
import pandas as pd
#conexion a la base de datos

conexion = mysql.connector.connect(
    host="localhost", #127.1.1
    user="root",
    password="admin",
    database="tienda",
    port="3306"
)

cursor = conexion.cursor()

def leer_datos():
    cursor.execute("select * from clientes where nombre like 'j%';")
    resultado = cursor.fetchall()
    table = PrettyTable()
    table.field_names = ["id", "nombre", "correo", "edad"]
    for fila in resultado:
        table.add_row([fila[0], fila[1],fila[2], fila[3]])
    print(table)
        
def crear_cliente(nombre, correo, edad):
    sql = f"INSERT INTO clientes(nombre,correo,edad) VALUES(%s, %s, %s);"
    cursor.execute(sql, (nombre, correo, edad))
    conexion.commit()
    print("cliente creado")
    
def login(nombre, password):
    sql = f"select * from usuarios where nombre = %s and pass = %s;"
    cursor.execute(sql,(nombre, password))
    resultado = cursor.fetchone()
    if resultado:
        print("login exitoso")
        return True
    print("login fallido")
    return False

def actualizar_cliente(id_cliente, nombre):
    sql = "update clientes set nombre = %s where id = %s"
    cursor.execute(sql, (nombre, id_cliente))
    conexion.commit()
    sql2 = "select * from clientes where nombre = %s"
    cursor.execute(sql2, (nombre, ))
    cliente = cursor.fetchone()
    if cliente:
        print("actualizacion exitosa")
    else:
        print("no se actualizo correctamente")
        
def delete_cliente(id_cliente):
    sql = "delete from clientes where id = %s"
    cursor.execute(sql, (id_cliente, ))
    conexion.commit()
    sql2 = "select * from clientes where id = %s"
    cursor.execute(sql2, (id_cliente, ))
    resultado = cursor.fetchone()
    if resultado:
        print("el cliente no se pudo eliminar")
    else:
        print("el cliente se elimino correctamente")
        
def leer_pandas():
    sql = "select * from clientes;"
    df = pd.read_sql(sql, conexion)
    table = PrettyTable()
    table.field_names = df.columns.tolist()
    for fila in df.values.tolist():
        table.add_row(fila, divider=True)
    print(table)
            

leer_datos()
leer_pandas()
#crear_cliente("brayan", "brayan@gmail.com",22)
#username = input("ingrese su nombre usuario: ")
#passw = input("ingrese su contraseña: ")
#login(username, passw)
#actualizar_cliente(2, "kevin")
#delete_cliente(4)

conexion.close()
cursor.close()