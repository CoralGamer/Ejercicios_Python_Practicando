# Este es un comentario en mi primer app de .py de hola mundo
import sys
def main():
    print(f"Hola Mundo, desde python {sys.version}")
if __name__ == "__main__":
    main()
    print(f"Estoy usando {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    print(f"El interprete se encuentra ubicado en: {sys.executable}")
    
    try:
        import math
        import random
        import datetime
        print("Módulos básicos importados correctamente.")
    except ImportError as e:
        print(f"Error al importar módulos: {e}")
