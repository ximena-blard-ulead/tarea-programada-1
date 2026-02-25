import random
import struct
import time
from datetime import date

COUNT_STRUCT = struct.Struct(">I")

NAME_LEN = 40
PROV_LEN = 20
CANT_LEN = 20
DIST_LEN = 20

RECORD_STRUCT = struct.Struct(
    f">I {NAME_LEN}s B I {PROV_LEN}s {CANT_LEN}s {DIST_LEN}s"
)

RECORD_SIZE = RECORD_STRUCT.size

def pack_str(text: str, size: int) -> bytes:
    b = text.encode("utf-8")
    return b[:size].ljust(size, b"\0")

NOMBRES = [
    "Mario","Ana","Luis","Sofía","Carlos","María","Jorge",
    "Ximena","Francis","Chris","Tomás","Liliana","Sean","Mia",
    "Noah","Mary","Luca","Nicole"
]

PROVINCIAS = [
    ("San José", ["San José", "Escazú", "Desamparados"]),
    ("Alajuela", ["Alajuela", "San Ramón", "Grecia"]),
    ("Cartago", ["Cartago", "Paraíso", "La Unión"]),
    ("Puntarenas", ["Puntarenas", "Quepos", "Garabito"]),
    ("Heredia", ["Heredia", "Belén", "San Isidro"]),
    ("Limón", ["Limón", "Pococí", "Siquirres"]),
    ("Guanacaste", ["Liberia", "Nicoya", "Santa Cruz"]),

    # inventadas
    ("Monteluz", ["Brisa","Altura","Claro"]),
    ("Río Claro", ["Puente","Ribera","Cascada"]),
    ("Valle Verde", ["Prado","Bosque","Colina"]),
]

DISTRITOS = ["Centro","Norte","Sur","Este","Oeste"]

def random_birthdate(rng):
    y = rng.randint(1950, 2010)
    m = rng.randint(1, 12)
    d = rng.randint(1, 28)
    return date(y, m, d)

def generar_archivo(nombre_archivo: str, cantidad: int):

    # asegurar extensión .bin
    if not nombre_archivo.endswith(".bin"):
        nombre_archivo += ".bin"

    rng = random.Random(time.time())

    # numeros aleatorios únicos y ordenados
    numeros = sorted(random.sample(range(1, cantidad * 10), cantidad))

    with open(nombre_archivo, "wb") as f:

        # guardar cantidad registros
        f.write(COUNT_STRUCT.pack(cantidad))

        # insertar registros YA ORDENADOS
        for numero in numeros:

            prov, cantones = rng.choice(PROVINCIAS)
            canton = rng.choice(cantones)
            distrito = rng.choice(DISTRITOS)

            nac = random_birthdate(rng)
            today = date.today()

            edad = today.year - nac.year - (
                (today.month, today.day) < (nac.month, nac.day)
            )
            edad = max(0, min(255, edad))

            nombre = rng.choice(NOMBRES)

            packed = RECORD_STRUCT.pack(
                numero,
                pack_str(nombre, NAME_LEN),
                edad,
                nac.toordinal(),
                pack_str(prov, PROV_LEN),
                pack_str(canton, CANT_LEN),
                pack_str(distrito, DIST_LEN),
            )

            f.write(packed)

    print(f"\nArchivo generado correctamente: {nombre_archivo}")