import streamlit as st
from langchain.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from datetime import datetime

# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="Evaluador de Acoplamiento y Cohesión",
    page_icon="🧩",
    layout="wide"
)

# =========================================================
# LLM
# =========================================================

def load_llm():
    return ChatOllama(
        model="mistral",
        temperature=0.1
    )

# =========================================================
# PROMPT
# =========================================================

template = """
Actúa como un Principal Software Architect especializado en:
- Software Architecture
- Coupling & Cohesion Analysis
- Microservices
- Modular Monoliths
- Clean Architecture
- DDD
- Refactoring
- Distributed Systems
- Maintainability
- Structural Analysis
- Architecture Governance

NO repitas el prompt.
NO copies instrucciones.
Devuelve únicamente el informe final.

====================================================
CONTEXTO DEL SISTEMA
====================================================

Tipo arquitectura:
{architecture_type}

Stack tecnológico:
{tech_stack}

Módulos o microservicios:
{modules}

Dependencias actuales:
{dependencies}

Comunicación:
{communication}

Problemas actuales:
{current_problems}

Descripción sistema:
{system_description}

====================================================
OBJETIVO
====================================================

Analiza:
- acoplamiento
- cohesión
- dependencias circulares
- modularidad
- responsabilidades
- bounded contexts
- hotspots estructurales

====================================================
RESPUESTA ESPERADA
====================================================

# 🧩 Coupling & Cohesion Analysis Report

Fecha:
{date}

====================================================
# 1. 📊 Evaluación global
====================================================

Genera:
- score global 0-100
- nivel de riesgo
- mantenibilidad
- complejidad estructural

====================================================
# 2. 🔥 Problemas críticos detectados
====================================================

Identifica:
- módulos demasiado acoplados
- baja cohesión
- god services
- responsabilidades mezcladas
- shared database anti-pattern
- orchestration issues

====================================================
# 3. 🔗 Análisis de acoplamiento
====================================================

Evalúa:
- acoplamiento estructural
- acoplamiento temporal
- acoplamiento de datos
- acoplamiento síncrono

Genera tabla:

| Módulo | Nivel acoplamiento | Riesgo | Severidad |

====================================================
# 4. 🧱 Análisis de cohesión
====================================================

Evalúa:
- responsabilidad única
- cohesión funcional
- límites de dominio
- consistencia modular

Genera tabla:

| Módulo | Cohesión | Problemas |

====================================================
# 5. 🔄 Dependencias circulares
====================================================

Detecta:
- ciclos
- dependencias peligrosas
- ownership ambiguo
- módulos legacy críticos

====================================================
# 6. 🚨 Riesgos arquitectónicos
====================================================

Identifica:
- hotspots
- SPOFs
- módulos frágiles
- riesgos de despliegue
- riesgos evolutivos

====================================================
# 7. 📈 Riesgos de escalabilidad
====================================================

Analiza:
- módulos no escalables
- dependencias bloqueantes
- cuellos de botella
- shared state

====================================================
# 8. 🛠️ Refactorización recomendada
====================================================

Propón:
- desacoplamiento
- división servicios
- modularización
- event-driven
- bounded contexts
- anti-corruption layers

====================================================
# 9. 🧭 Roadmap de mejora
====================================================

Fase 1:
Quick wins

Fase 2:
Refactors estructurales

Fase 3:
Modernización arquitectónica

====================================================
# 10. 📊 Tabla de scoring
====================================================

| Categoría | Score | Riesgo |
|-----------|-------|--------|

Categorías:
- Acoplamiento
- Cohesión
- Modularidad
- Escalabilidad
- Mantenibilidad
- Complejidad
- Evolución futura

====================================================
# 11. 🌐 Diagramas Mermaid
====================================================

Genera:
- dependencias actuales
- ciclos detectados
- hotspots
- arquitectura propuesta
- desacoplamiento

====================================================
# 12. 🎯 Conclusión ejecutiva
====================================================

Resume:
- estado estructural
- urgencia refactorización
- riesgos negocio
- coste futuro
"""

prompt = PromptTemplate(
    input_variables=[
        "architecture_type",
        "tech_stack",
        "modules",
        "dependencies",
        "communication",
        "current_problems",
        "system_description",
        "date"
    ],
    template=template
)

# =========================================================
# UI
# =========================================================

st.title("🧩 Evaluador de Acoplamiento y Cohesión")

st.caption(
    "Analiza modularidad, cohesión, dependencias y riesgos estructurales"
)

# =========================================================
# INPUTS
# =========================================================

st.markdown("## 📋 Información del sistema")

col1, col2 = st.columns(2)

with col1:

    architecture_type = st.selectbox(
        "Tipo arquitectura",
        (
            "Monolito",
            "Monolito modular",
            "Microservicios",
            "Hexagonal",
            "Event-Driven",
            "Híbrida"
        )
    )

    tech_stack = st.text_area(
        "Stack tecnológico",
        placeholder="Python, FastAPI, PostgreSQL, Kafka..."
    )

    modules = st.text_area(
        "Módulos o microservicios",
        placeholder="""
- auth-service
- payment-service
- order-service
- inventory-service
"""
    )

    communication = st.text_area(
        "Comunicación",
        placeholder="""
REST síncrono entre servicios.
Kafka para eventos.
"""
    )

with col2:

    dependencies = st.text_area(
        "Dependencias actuales",
        placeholder="""
order-service depende de:
- payment-service
- inventory-service
- notification-service
"""
    )

    current_problems = st.text_area(
        "Problemas actuales",
        placeholder="""
- despliegues coordinados
- latencia alta
- dependencias circulares
- shared DB
"""
    )

system_description = st.text_area(
    "Descripción sistema",
    height=220,
    placeholder="""
Sistema e-commerce basado en microservicios desplegado en AWS.
"""
)

# =========================================================
# VALIDACIÓN
# =========================================================

missing = []

if not tech_stack:
    missing.append("stack tecnológico")

if not modules:
    missing.append("módulos")

if not dependencies:
    missing.append("dependencias")

if not system_description:
    missing.append("descripción sistema")

# =========================================================
# GENERACIÓN
# =========================================================

st.markdown("---")

if st.button(
    "🚀 Analizar acoplamiento y cohesión",
    type="primary",
    disabled=bool(missing)
):

    with st.spinner("Analizando estructura y modularidad..."):

        llm = load_llm()

        formatted_prompt = prompt.format(
            architecture_type=architecture_type,
            tech_stack=tech_stack,
            modules=modules,
            dependencies=dependencies,
            communication=communication if communication else "No especificada",
            current_problems=current_problems if current_problems else "No especificados",
            system_description=system_description,
            date=datetime.now().strftime("%d/%m/%Y")
        )

        response = llm.invoke([
            HumanMessage(content=formatted_prompt)
        ])

        result = response.content.strip()

        # Anti prompt echo
        if "CONTEXTO DEL SISTEMA" in result:
            response = llm.invoke([
                HumanMessage(
                    content="""
NO repitas el prompt.
Devuelve únicamente el informe técnico final.
"""
                )
            ])

            result = response.content

    st.success("Análisis completado")

    st.markdown(result)

    # =====================================================
    # DESCARGAS
    # =====================================================

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="📥 Descargar Markdown",
            data=result,
            file_name="coupling_cohesion_report.md",
            mime="text/markdown"
        )

    with col2:
        st.download_button(
            label="📄 Descargar TXT",
            data=result,
            file_name="coupling_cohesion_report.txt",
            mime="text/plain"
        )

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🧩 Evaluación incluida")

    st.write("✔ Acoplamiento estructural")
    st.write("✔ Cohesión funcional")
    st.write("✔ Dependencias circulares")
    st.write("✔ Hotspots")
    st.write("✔ Shared DB anti-pattern")
    st.write("✔ Bounded contexts")
    st.write("✔ Modularización")
    st.write("✔ Riesgos evolutivos")
    st.write("✔ Refactorización")
    st.write("✔ Diagramas Mermaid")

    st.markdown("---")

    st.markdown("## ⚙️ Stack")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- LangChain")
    st.write("- Ollama")
    st.write("- Llama3")

    st.markdown("---")

    st.caption("AI Coupling & Cohesion Analysis Platform")