from database import conectar

conexion = conectar()
cursor = conexion.cursor()

print("TABLAS:")

cursor.execute("""
SELECT name FROM sqlite_master
WHERE type='table'
""")

for tabla in cursor.fetchall():
    print(tabla)


print("\nPRODUCTOS:")

try:
    cursor.execute("SELECT * FROM productos")

    for producto in cursor.fetchall():
        print(producto)

except Exception as e:
    print(e)


print("\nCLIENTES:")

try:
    cursor.execute("SELECT * FROM clientes")

    for cliente in cursor.fetchall():
        print(cliente)

except Exception as e:
    print(e)


conexion.close()