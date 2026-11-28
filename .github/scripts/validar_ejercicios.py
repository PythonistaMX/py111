#!/usr/bin/env python3
"""Valida la estructura y la sintaxis de los enunciados en ejercicios/.

No ejecuta esas plantillas: las celdas de solución van vacías o con el
marcador ... a propósito. Si la carpeta aún no existe, se omite sin fallo.
"""

from __future__ import annotations

import ast
import glob
import os
import sys

import nbformat

COMANDOS_INSTALACION = {"pip", "pip3", "conda"}


def listar() -> list[str]:
    rutas = sorted(glob.glob(os.path.join("ejercicios", "[0-9][0-9]_*.ipynb")))
    return [p for p in rutas if "Copy" not in os.path.basename(p)]


def fuente(cell) -> str:
    src = cell.source
    if isinstance(src, list):
        return "".join(src)
    return src or ""


def empieza_con_cell_magic(texto: str) -> bool:
    for linea in texto.splitlines():
        if linea.strip():
            return linea.lstrip().startswith("%%")
    return False


def fuente_para_compilar(texto: str) -> str:
    lineas = []
    for linea in texto.splitlines():
        t = linea.lstrip()
        if t.startswith(("%", "!")):
            continue
        primer = t.split(None, 1)[0] if t.strip() else ""
        if primer in COMANDOS_INSTALACION:
            continue
        lineas.append(linea)
    return "\n".join(lineas)


def main() -> int:
    if not os.path.isdir("ejercicios"):
        print("[VALIDACIÓN] La carpeta ejercicios/ aún no existe; se omite.")
        return 0

    rutas = listar()
    if not rutas:
        print("[VALIDACIÓN] No hay cuadernos en ejercicios/; se omite.")
        return 0

    fallas: list[str] = []
    for path in rutas:
        nb = nbformat.read(path, as_version=4)
        nbformat.validate(nb)
        for i, cell in enumerate(nb.cells):
            if cell.cell_type != "code":
                continue
            texto = fuente(cell)
            if empieza_con_cell_magic(texto):
                continue
            texto = fuente_para_compilar(texto)
            if not texto.strip():
                continue
            try:
                compile(
                    texto,
                    f"{path}[{i}]",
                    "exec",
                    flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT | ast.PyCF_ONLY_AST,
                )
            except SyntaxError as exc:
                fallas.append(
                    f"{path} celda {i}: {exc.msg} (línea {exc.lineno})"
                )
        print(f"[OK] {path}")

    if fallas:
        print("\n[VALIDACIÓN] Fallaron:", *fallas, sep="\n  - ")
        return 1
    print(
        f"[VALIDACIÓN] Estructura y sintaxis correctas "
        f"en {len(rutas)} enunciados."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
