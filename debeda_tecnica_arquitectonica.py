import streamlit as st
from langchain.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from datetime import datetime

# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="Evaluador de Deuda Técnica Arquitectónica",
    page_icon="🏛️",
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
- Technical Debt Analysis
- Software Architecture
- Distributed Systems
- Monoliths and Microservices
- Refactoring
- Architecture Governance
- Scalability
- Maintainability
- DDD
- Clean Architecture
- Cloud-Native Systems

NO repitas el prompt.
NO copies el contexto recibido.
Devuelve únicamente el análisis final.

====================================================
CONTEXTO DEL SISTEMA
====================================================

Tipo de arquitectura:
{architecture_type}

Stack tecnológico:
{tech_stack}

Número de servicios/módulos:
{num_modules}

Sistema:
{system_description}

Dependencias y comunicación:
{dependencies}

Problemas actuales:
{current_problems}

Módulos críticos:
{critical_modules}

====================================================
OBJETIVO
====================================================

Analiza la deuda técnica arquitectónica del sistema.

Debes evaluar:

1. Complejidad arquitectónica global
2. Acoplamiento estructural
3. Cohesión de módulos
4. Dependencias peligrosas
5. Riesgos de escalabilidad
6. Riesgos de mantenibilidad
7. Single Points of Failure
8. Riesgos organizacionales
9. Complejidad operativa
10. Riesgo evolutivo

====================================================
RESPUESTA ESPERADA
====================================================

# 🏛️ Architectural Technical Debt Report

Fecha:
{date}

====================================================
# 1. 📊 Score global de deuda técnica
====================================================

Genera score:
- 0-100
- Low / Medium / High / Critical

Incluye explicación.

====================================================
# 2. 🔥 Top problemas arquitectónicos
====================================================

Identifica:
- top 10 problemas
- impacto
- severidad
- coste técnico

====================================================
# 3. 🧱 Acoplamiento estructural
====================================================

Analiza:
- dependencias circulares
- coupling excesivo
- bases de datos compartidas
- llamadas síncronas problemáticas

Genera tabla:
| Módulo | Nivel acoplamiento | Riesgo |

====================================================
# 4. 🧩 Cohesión y bounded contexts
====================================================

Evalúa:
- separación de dominios
- responsabilidades mezcladas
- violaciones SRP
- límites de contexto

====================================================
# 5. ⚠️ Complejidad arquitectónica
====================================================

Evalúa:
- complejidad global
- complejidad operativa
- complejidad de despliegue
- complejidad cognitiva

====================================================
# 6. 🚨 Riesgos críticos
====================================================

Detecta:
- SPOFs
- hotspots
- módulos legacy
- zonas peligrosas

====================================================
# 7. 📈 Riesgo de escalabilidad
====================================================

Analiza:
- bottlenecks
- servicios no escalables
- bases de datos críticas
- limitaciones cloud

====================================================
# 8. 🔍 Riesgo organizacional
====================================================

Evalúa:
- ownership difuso
- dependencias entre equipos
- despliegues coordinados
- dificultad onboarding

====================================================
# 9. 🛠️ Prioridades de refactorización
====================================================

Genera roadmap:

Quick wins
Mid-term refactors
Long-term redesign

====================================================
# 10. 🧭 Plan de modernización
====================================================

Incluye:
- desacoplamiento
- migración progresiva
- event-driven
- modularización
- observabilidad
- resiliencia

====================================================
# 11. 📊 Tabla de scoring
====================================================

Genera tabla:

| Categoría | Score | Riesgo |
|-----------|-------|--------|

Categorías:
- Escalabilidad
- Mantenibilidad
- Acoplamiento
- Resiliencia
- Observabilidad
- Complejidad
- Seguridad
- Evolución futura

====================================================
# 12. 🌐 Diagramas Mermaid
====================================================

Genera:
- dependencias actuales
- hotspots
- arquitectura objetivo
- desacoplamiento propuesto

====================================================
# 13. 🎯 Conclusión ejecutiva
====================================================

Resume:
- estado arquitectónico
- urgencia
- coste futuro
- riesgos de negocio
"""

prompt = PromptTemplate(
    input_variables=[
        "architecture_type",
        "tech_stack",
        "num_modules",
        "system_description",
        "dependencies",
        "current_problems",
        "critical_modules",
        "date"
    ],
    template=template
)

# =========================================================
# UI
# =========================================================

st.title("🏛️ Evaluador de Deuda Técnica Arquitectónica")

st.caption(
    "Analiza deuda técnica estructural, acoplamiento, complejidad y riesgos arquitectónicos"
)

# =========================================================
# INPUTS
# =========================================================

st.markdown("## 📋 Información del sistema")

col1, col2 = st.columns(2)

with col1:

    architecture_type = st.selectbox(
        "Tipo de arquitectura",
        (
            "Monolito",
            "Microservicios",
            "Event-Driven",
            "Hexagonal",
            "Modular Monolith",
            "Híbrida"
        )
    )

    tech_stack = st.text_area(
        "Stack tecnológico",
        placeholder="Python, FastAPI, PostgreSQL, Redis, Kubernetes..."
    )

    num_modules = st.number_input(
        "Número aproximado de módulos/servicios",
        min_value=1,
        max_value=500,
        value=12
    )

    critical_modules = st.text_area(
        "Módulos críticos",
        placeholder="""
- payment-service
- order-service
- auth-service
"""
    )

with col2:

    dependencies = st.text_area(
        "Dependencias y comunicación",
        placeholder="""
REST síncrono entre servicios.
RabbitMQ para eventos.
Base de datos compartida entre inventory y orders.
"""
    )

    current_problems = st.text_area(
        "Problemas actuales",
        placeholder="""
- latencia alta
- despliegues peligrosos
- timeouts
- acoplamiento
"""
    )

system_description = st.text_area(
    "Descripción completa del sistema",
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

if not system_description:
    missing.append("descripción del sistema")

if not dependencies:
    missing.append("dependencias")

# =========================================================
# GENERACIÓN
# =========================================================

st.markdown("---")

if st.button(
    "🚀 Analizar deuda técnica arquitectónica",
    type="primary",
    disabled=bool(missing)
):

    with st.spinner("Analizando arquitectura y deuda técnica..."):

        llm = load_llm()

        formatted_prompt = prompt.format(
            architecture_type=architecture_type,
            tech_stack=tech_stack,
            num_modules=num_modules,
            system_description=system_description,
            dependencies=dependencies,
            current_problems=current_problems
            if current_problems
            else "No especificados",
            critical_modules=critical_modules
            if critical_modules
            else "No especificados",
            date=datetime.now().strftime("%d/%m/%Y")
        )

        response = llm.invoke([
            HumanMessage(content=formatted_prompt)
        ])

        result = response.content.strip()

        # Anti prompt-echo
        if "CONTEXTO DEL SISTEMA" in result:
            response = llm.invoke([
                HumanMessage(
                    content="""
NO repitas el prompt.
NO copies instrucciones.
Devuelve únicamente el informe final.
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
            file_name="architectural_technical_debt.md",
            mime="text/markdown"
        )

    with col2:
        st.download_button(
            label="📄 Descargar TXT",
            data=result,
            file_name="architectural_technical_debt.txt",
            mime="text/plain"
        )

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🏛️ Evaluación incluida")

    st.write("✔ Acoplamiento estructural")
    st.write("✔ Cohesión")
    st.write("✔ Hotspots")
    st.write("✔ SPOFs")
    st.write("✔ Riesgo escalabilidad")
    st.write("✔ Complejidad")
    st.write("✔ Riesgo organizacional")
    st.write("✔ Roadmap refactorización")
    st.write("✔ Diagramas Mermaid")

    st.markdown("---")

    st.markdown("## ⚙️ Stack")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- LangChain")
    st.write("- Ollama")
    st.write("- Llama3")

    st.markdown("---")

    st.caption("AI Architectural Technical Debt Platform")