"""Punto de entrada común para los agentes."""

from __future__ import annotations

import argparse
import importlib
import sys
from typing import Any


def _cargar_grafo(nombre_agente: str) -> Any:
    try:
        modulo = importlib.import_module(f"src.{nombre_agente}.graph")
    except ModuleNotFoundError as error:
        raise SystemExit(f"No existe el agente '{nombre_agente}'.") from error
    if not hasattr(modulo, "get_graph"):
        raise SystemExit(
            f"El agente '{nombre_agente}' no expone la función get_graph()."
        )
    return modulo.get_graph()


def _imprimir_plan(state: dict) -> None:
    print("\nPlan completo:\n")
    for numero, (paso, recomendacion) in enumerate(
        zip(state["pasos"], state["recomendaciones"]), start=1
    ):
        print(f"{numero}. {paso}")
        print(f"   Recomendación: {recomendacion}\n")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Ejecuta un agente LangGraph.")
    parser.add_argument("agente", help="Nombre del agente dentro de src/")
    parser.add_argument("consulta", nargs="*", help="Consulta del usuario")
    parser.add_argument("--saltos", action="store_true", help="Muestra los saltos")
    parser.add_argument(
        "--diagrama", action="store_true", help="Imprime el diagrama Mermaid"
    )
    args = parser.parse_args()

    graph = _cargar_grafo(args.agente)
    if args.diagrama:
        print(graph.get_graph().draw_mermaid())
        return

    consulta = " ".join(args.consulta).strip()
    if not consulta:
        consulta = input("Consulta: ").strip()
    if not consulta:
        raise SystemExit("La consulta no puede estar vacía.")

    estado_inicial = {
        "consulta": consulta,
        "pasos": [],
        "indice": 0,
        "recomendaciones": [],
    }
    estado_final = estado_inicial
    for actualizacion in graph.stream(estado_inicial, stream_mode="updates"):
        estado_final = {**estado_final, **_combinar_actualizacion(actualizacion)}
        if args.saltos:
            for nodo, cambios in actualizacion.items():
                if nodo == "recomendador":
                    paso = estado_final["indice"]
                    print(f"[salto] recomendador -> paso {paso}")
                else:
                    print(f"[salto] {nodo}")
    _imprimir_plan(estado_final)


def _combinar_actualizacion(actualizacion: dict) -> dict:
    """Extrae la actualización del único nodo emitido por LangGraph."""
    resultado: dict = {}
    for cambios in actualizacion.values():
        resultado.update(cambios)
    return resultado


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nEjecución cancelada.")
