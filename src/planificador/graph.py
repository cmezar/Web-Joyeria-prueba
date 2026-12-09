"""Grafo LangGraph del agente planificador."""

from __future__ import annotations

import os
from typing import TypedDict

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import END, START, StateGraph
from pydantic import BaseModel, Field

from .prompts import PLANIFICADOR_SYSTEM, RECOMENDADOR_SYSTEM


class Plan(BaseModel):
    pasos: list[str] = Field(description="Lista de los pasos a ejecutar.")


class PlanificadorState(TypedDict):
    consulta: str
    pasos: list[str]
    indice: int
    recomendaciones: list[str]


def _create_llm() -> ChatGoogleGenerativeAI:
    """Crea Gemini únicamente cuando el grafo se va a ejecutar."""
    load_dotenv()
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Falta GOOGLE_API_KEY o GEMINI_API_KEY en el archivo .env."
        )
    return ChatGoogleGenerativeAI(
        model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
        google_api_key=api_key,
        temperature=0,
    )


def planificador_node(state: PlanificadorState) -> dict:
    llm = _create_llm().with_structured_output(Plan)
    plan = llm.invoke(
        [
            SystemMessage(content=PLANIFICADOR_SYSTEM),
            HumanMessage(content=state["consulta"]),
        ]
    )
    return {"pasos": plan.pasos, "indice": 0, "recomendaciones": []}


def recomendador_node(state: PlanificadorState) -> dict:
    indice = state["indice"]
    paso = state["pasos"][indice]
    recomendacion = _create_llm().invoke(
        [
            SystemMessage(content=RECOMENDADOR_SYSTEM),
            HumanMessage(content=f"Paso que debes explicar:\n{paso}"),
        ]
    )
    recomendaciones = [
        *state["recomendaciones"],
        _contenido_a_texto(recomendacion.content),
    ]
    return {"recomendaciones": recomendaciones, "indice": indice + 1}


def _contenido_a_texto(contenido: object) -> str:
    """Convierte texto o bloques de contenido de Gemini a texto legible."""
    if isinstance(contenido, str):
        return contenido
    if isinstance(contenido, list):
        partes = []
        for bloque in contenido:
            if isinstance(bloque, dict) and "text" in bloque:
                partes.append(str(bloque["text"]))
            else:
                partes.append(str(bloque))
        return "".join(partes)
    return str(contenido)


def _siguiente_paso(state: PlanificadorState) -> str:
    if state["indice"] < len(state["pasos"]):
        return "recomendador"
    return "fin"


def get_graph():
    """Construye y compila el grafo sin ejecutar el modelo."""
    builder = StateGraph(PlanificadorState)
    builder.add_node("planificador", planificador_node)
    builder.add_node("recomendador", recomendador_node)
    builder.add_edge(START, "planificador")
    builder.add_edge("planificador", "recomendador")
    builder.add_conditional_edges(
        "recomendador",
        _siguiente_paso,
        {"recomendador": "recomendador", "fin": END},
    )
    return builder.compile()
