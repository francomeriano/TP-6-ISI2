import json
import sys


def get_token(key="token1"):
    try:
        with open("sitedata.json", "r") as f:
            data = json.load(f)

        if key in data:
            return data[key]
        else:
            return "Clave no encontrada"

    except FileNotFoundError:
        return "Archivo sitedata.json no encontrado"

    except json.JSONDecodeError:
        return "Error en formato JSON"


if __name__ == "__main__":
    key = sys.argv[1] if len(sys.argv) > 1 else "token1"
    print(get_token(key))