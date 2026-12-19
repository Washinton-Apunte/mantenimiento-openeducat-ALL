"""Cuenta las pruebas automatizadas de cada módulo y cuántas no tienen ninguna aserción.

Uso, desde la carpeta del repositorio:
    python practica/area2/contar_aserciones.py openeducat_timetable openeducat_attendance openeducat_assignment openeducat_exam

Una prueba es una función que empieza con test_ dentro de una clase.
Se considera que tiene aserción si llama a algún método self.assert... o self.fail...
"""
import ast
import glob
import sys


def revisar(modulo):
    total = 0
    sin_asercion = []
    for archivo in sorted(glob.glob(f"{modulo}/tests/test_*.py")):
        with open(archivo, encoding="utf-8") as f:
            arbol = ast.parse(f.read())
        for clase in (n for n in ast.walk(arbol) if isinstance(n, ast.ClassDef)):
            for funcion in clase.body:
                if isinstance(funcion, ast.FunctionDef) and funcion.name.startswith("test_"):
                    total += 1
                    tiene = any(
                        isinstance(n, ast.Attribute) and n.attr.startswith(("assert", "fail"))
                        for n in ast.walk(funcion)
                    )
                    if not tiene:
                        sin_asercion.append(f"{archivo.split('/')[-1]}: {clase.name}.{funcion.name}")
    return total, sin_asercion


suma_total = suma_sin = 0
for modulo in sys.argv[1:]:
    total, sin_asercion = revisar(modulo)
    suma_total += total
    suma_sin += len(sin_asercion)
    print(f"{modulo}: {total} pruebas, {len(sin_asercion)} sin aserciones")
    for nombre in sin_asercion:
        print(f"    {nombre}")
print(f"Total: {suma_total} pruebas, {suma_sin} sin aserciones")
