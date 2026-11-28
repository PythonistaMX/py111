#!/usr/bin/env python3
"""Ejecuta los cuadernos del curso con nbclient, sin guardar cambios.

Respeta las etiquetas raises-exception (error didáctico esperado) y
skip-execution (la celda no se ejecuta). Si la carpeta soluciones/ no
existe o aún no tiene cuadernos, se omite sin fallo.
"""

from __future__ import annotations

import glob
import os
import shutil
import sys
import tempfile

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

TIMEOUT_SEGUNDOS = 180


def listar_cuadernos() -> list[str]:
    rutas = sorted(glob.glob("[0-9][0-9]_*.ipynb"))
    rutas += sorted(
        glob.glob(os.path.join("soluciones", "[0-9][0-9]_*_soluciones.ipynb"))
    )
    return [p for p in rutas if "Copy" not in os.path.basename(p)]


def avisar_soluciones() -> None:
    if not os.path.isdir("soluciones"):
        print("[EJECUCIÓN] La carpeta soluciones/ aún no existe; se omite.")
        return
    patron = os.path.join("soluciones", "[0-9][0-9]_*_soluciones.ipynb")
    if not glob.glob(patron):
        print("[EJECUCIÓN] No hay cuadernos en soluciones/; se omite esa carpeta.")


def ejecutar(path: str) -> None:
    nb = nbformat.read(path, as_version=4)
    tmp = tempfile.mkdtemp(prefix="nbexec_")
    try:
        cliente = NotebookClient(
            nb,
            timeout=TIMEOUT_SEGUNDOS,
            kernel_name="python3",
            allow_errors=False,
            skip_cells_with_tag="skip-execution",
            resources={"metadata": {"path": tmp}},
        )
        cliente.execute()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main() -> int:
    rutas = listar_cuadernos()
    if not rutas:
        print("[EJECUCIÓN] No se encontraron notebooks.", file=sys.stderr)
        return 1

    avisar_soluciones()

    fallas: list[str] = []
    for path in rutas:
        try:
            ejecutar(path)
        except CellExecutionError as exc:
            print(f"[FAIL] {path}: {exc}")
            fallas.append(path)
            continue
        except Exception as exc:  # noqa: BLE001
            print(f"[FAIL] {path}: {type(exc).__name__}: {exc}")
            fallas.append(path)
            continue
        print(f"[OK] {path}")

    if fallas:
        print("\n[EJECUCIÓN] Fallaron:", *fallas, sep="\n  - ")
        return 1
    print(f"[EJECUCIÓN] Se ejecutaron {len(rutas)} cuadernos sin error.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
