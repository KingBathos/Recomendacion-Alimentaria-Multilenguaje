"""
Wrapper para iniciar el servidor web desde el paquete python.src.
"""
from pathlib import Path
import sys

ruta_raiz = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ruta_raiz))

from server import main

if __name__ == "__main__":
    main()
