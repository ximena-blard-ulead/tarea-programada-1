import struct
from datetime import date

COUNT_STRUCT = struct.Struct(">I")

NAME_LEN = 40
PROV_LEN = 20
CANT_LEN = 20
DIST_LEN = 20

# IMPORTANTE: incluye numero_empleado (I)
RECORD_STRUCT = struct.Struct(f">I {NAME_LEN}s B I {PROV_LEN}s {CANT_LEN}s {DIST_LEN}s")
RECORD_SIZE = RECORD_STRUCT.size


def unpack_fixed_str(b: bytes) -> str:
    return b.split(b"\0", 1)[0].decode("utf-8", errors="replace")


def read_record_at(filename: str, position_1based: int):

    with open(filename, "rb") as f:

        (n,) = COUNT_STRUCT.unpack(f.read(COUNT_STRUCT.size))

        if position_1based < 1 or position_1based > n:
            return None

        offset = COUNT_STRUCT.size + (position_1based - 1) * RECORD_SIZE
        f.seek(offset)

        data = f.read(RECORD_SIZE)

        if len(data) != RECORD_SIZE:
            return None

        num_emp, nombre_b, edad, fecha_ord, prov_b, canton_b, dist_b = RECORD_STRUCT.unpack(data)

        return {
            "numero_empleado": num_emp,
            "nombre": unpack_fixed_str(nombre_b),
            "edad": edad,
            "fecha_nacimiento": date.fromordinal(fecha_ord),
            "provincia": unpack_fixed_str(prov_b),
            "canton": unpack_fixed_str(canton_b),
            "distrito": unpack_fixed_str(dist_b),
        }

def buscar_por_numero(filename: str, numero: int):

    with open(filename, "rb") as f:

        (n,) = COUNT_STRUCT.unpack(f.read(COUNT_STRUCT.size))

        left = 0
        right = n - 1

        while left <= right:

            mid = (left + right) // 2
            offset = COUNT_STRUCT.size + mid * RECORD_SIZE
            f.seek(offset)

            data = f.read(RECORD_SIZE)
            num_emp = RECORD_STRUCT.unpack(data)[0]

            if num_emp == numero:
                return read_record_at(filename, mid + 1)

            elif numero < num_emp:
                right = mid - 1
            else:
                left = mid + 1

        return None