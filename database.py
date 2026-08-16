import sqlite3
import os

# =============================
# CONFIGURACIÓN DE RUTAS ABSOLUTAS
# =============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CARPETA_DB = os.path.join(BASE_DIR, "database")
RUTA_DB = os.path.join(CARPETA_DB, "sistema.db")

# =============================
# CREAR CARPETA DATABASE
# =============================
os.makedirs(CARPETA_DB, exist_ok=True)

# =============================
# CONEXIÓN
# =============================
def conectar():
    return sqlite3.connect(RUTA_DB)

# =============================
# CREAR TABLAS
# =============================
def crear_tablas():
    conexion = conectar()
    cursor = conexion.cursor()

    # TABLA USUARIOS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario TEXT UNIQUE NOT NULL,
        contraseña TEXT NOT NULL,
        nombre TEXT NOT NULL,
        rol TEXT NOT NULL
    )
    """)

    # TABLA CLIENTES
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        clave_acceso TEXT,
        nombres TEXT NOT NULL,
        apellidos TEXT,
        cedula_ruc TEXT,
        direccion TEXT,
        telefono TEXT,
        correo TEXT,
        ciudad TEXT,
        estado TEXT DEFAULT 'ACTIVO'
    )
    """)

    # =============================
    # TABLA PRODUCTOS
    # =============================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo TEXT,
        descripcion TEXT NOT NULL,
        precio REAL NOT NULL,
        stock INTEGER DEFAULT 0,
        iva REAL DEFAULT 15
    )
    """)
    
    # ========================================================
    # TABLA FACTURAS
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS facturas(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            numero_factura TEXT,
            fecha TEXT,
            cliente_id INTEGER,
            subtotal15 REAL DEFAULT 0,
            subtotal8 REAL DEFAULT 0,
            subtotal5 REAL DEFAULT 0,
            subtotal0 REAL DEFAULT 0,
            iva REAL DEFAULT 0,
            total REAL DEFAULT 0,
            FOREIGN KEY(cliente_id) REFERENCES clientes(id)
        )
    """)

    # ========================================================
    # TABLA DETALLE FACTURA
    # ========================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detalle_factura(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            factura_id INTEGER,
            producto_id INTEGER,
            cantidad REAL,
            descripcion TEXT,
            precio_unitario REAL,
            porcentaje_iva REAL,
            total REAL,
            FOREIGN KEY(factura_id) REFERENCES facturas(id),
            FOREIGN KEY(producto_id) REFERENCES productos(id)
        )
    """)


    # TABLA PROVEEDORES (ESTA ES LA QUE FALTABA)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS proveedores(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        ruc TEXT,
        telefono TEXT,
        correo TEXT,
        direccion TEXT,
        estado TEXT DEFAULT 'ACTIVO'
    )
    """)

    # TABLA INGRESOS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ingresos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT,
        descripcion TEXT,
        cliente_id INTEGER,
        monto REAL,
        forma_pago TEXT,
        FOREIGN KEY(cliente_id) REFERENCES clientes(id)
    )
    """)

    # TABLA GASTOS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS gastos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT,
        descripcion TEXT,
        proveedor TEXT,
        valor REAL,
        categoria TEXT
    )
    """)

    # Tabla gastos migración de esquemas antiguos
    cursor.execute("PRAGMA table_info(gastos)")
    columnas_gastos = [fila[1] for fila in cursor.fetchall()]
    if "valor" not in columnas_gastos:
        cursor.execute("ALTER TABLE gastos ADD COLUMN valor REAL")
        if "monto" in columnas_gastos:
            cursor.execute("UPDATE gastos SET valor = monto WHERE valor IS NULL")
    if "categoria" not in columnas_gastos:
        cursor.execute("ALTER TABLE gastos ADD COLUMN categoria TEXT")

    # TABLA CUENTAS POR COBRAR
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cuentas_cobrar(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente_id INTEGER,
        factura TEXT,
        fecha TEXT,
        total REAL,
        abonado REAL DEFAULT 0,
        estado TEXT DEFAULT 'PENDIENTE',
        FOREIGN KEY(cliente_id) REFERENCES clientes(id)
    )
    """)

    # TABLA CUENTAS POR PAGAR
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cuentas_pagar(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        proveedor TEXT,
        descripcion TEXT,
        fecha TEXT,
        total REAL,
        abonado REAL DEFAULT 0,
        estado TEXT DEFAULT 'PENDIENTE'
    )
    """)

    # TABLA LIBRO DIARIO
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS libro_diario(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT,
        detalle TEXT,
        debe REAL,
        haber REAL
    )
    """)

# TABLA FACTURAS

    cursor.execute("""
CREATE TABLE IF NOT EXISTS facturacion(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    numero_factura TEXT,
    fecha TEXT,
    cliente_id INTEGER,
    subtotal REAL,
    iva REAL,
    total REAL,
    estado TEXT DEFAULT 'GUARDADA',
    FOREIGN KEY(cliente_id) REFERENCES clientes(id)
)
""")


# DETALLE FACTURA

    cursor.execute("""
CREATE TABLE IF NOT EXISTS detalle_factura(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    factura_id INTEGER,
    producto_id INTEGER,
    cantidad REAL,
    descripcion TEXT,
    precio REAL,
    iva REAL,
    total REAL,
    FOREIGN KEY(factura_id) REFERENCES facturas(id)
)
""")




    # TABLA ROL DE PAGOS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS rol_pagos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        empleado TEXT,
        sueldo REAL,
        bonos REAL,
        descuentos REAL,
        neto REAL,
        fecha TEXT
    )
    """)
    
    

    conexion.commit()
    conexion.close()

print("Base de datos actualizada: Tablas verificadas en:", RUTA_DB)

# Ejecutar migración/creación de tablas al importar el módulo
crear_tablas()

# =============================
# EJECUCIÓN DIRECTA
# =============================
if __name__ == "__main__":
    crear_tablas()