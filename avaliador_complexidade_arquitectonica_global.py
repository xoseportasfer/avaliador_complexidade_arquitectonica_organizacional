import streamlit as st
from langchain.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from datetime import datetime

# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="Evaluador de Complejidad Arquitectónica",
    page_icon="📊",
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
Actúa como un Principal Enterprise Architect especializado en:
- Software Architecture
- Distributed Systems
- Complexity Analysis
- Microservices
- Scalability
- Architecture Governance
- Event-Driven Systems
- Cloud-Native
- Platform Engineering
- System Design
- Architecture Metrics
- Technical Debt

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

Número servicios/módulos:
{num_services}

Servicios críticos:
{critical_services}

Dependencias:
{dependencies}

Flujos críticos:
{critical_flows}

Comunicación:
{communication}

Infraestructura:
{infrastructure}

Problemas actuales:
{current_problems}

Descripción sistema:
{system_description}

====================================================
OBJETIVO
====================================================

Calcula un índice de complejidad arquitectónica global.

Evalúa:
- complejidad estructural
- complejidad operativa
- acoplamiento
- dependencia entre servicios
- complejidad cognitiva
- complejidad de despliegue
- complejidad distribuida
- resiliencia
- escalabilidad
- maintainability

====================================================
RESPUESTA ESPERADA
====================================================

# 📊 Global Architecture Complexity Report

Fecha:
{date}

====================================================
# 1. 📈 Índice global de complejidad
====================================================

Genera:
- score global 0-100
- clasificación:
  - Simple
  - Moderada
  - Alta
  - Crítica

Explica:
- factores principales
- complejidad dominante
- riesgos futuros

====================================================
# 2. 🧠 Desglose de complejidad
====================================================

Evalúa:
- estructural
- operativa
- distribuida
- cognitiva
- despliegue
- observabilidad
- organizacional

Genera tabla:

| Categoría | Score | Riesgo |

====================================================
# 3. 🔗 Complejidad de dependencias
====================================================

Analiza:
- fan-in/fan-out
- dependency chains
- circular dependencies
- shared databases
- orchestration

Genera tabla:

| Servicio | Dependencias | Complejidad | Riesgo |

====================================================
# 4. ⚡ Complejidad distribuida
====================================================

Evalúa:
- comunicación síncrona
- eventos
- retries
- sagas
- latencia
- backpressure
- consistency

====================================================
# 5. ☁️ Complejidad operacional
====================================================

Analiza:
- Kubernetes
- CI/CD
- observabilidad
- despliegues
- rollback
- autoscaling
- incident management

====================================================
# 6. 🚨 Hotspots críticos
====================================================

Detecta:
- SPOFs
- módulos frágiles
- bottlenecks
- servicios críticos
- hotspots evolutivos

====================================================
# 7. 📈 Riesgo de escalabilidad
====================================================

Evalúa:
- escalado horizontal
- throughput
- acoplamiento
- límites cloud
- resiliencia

====================================================
# 8. 👥 Complejidad organizacional
====================================================

Analiza:
- ownership
- Conway's Law
- dependencias entre equipos
- cognitive load
- onboarding

====================================================
# 9. 🛠️ Recomendaciones de simplificación
====================================================

Propón:
- modularización
- desacoplamiento
- simplificación servicios
- event-driven
- bounded contexts
- platform engineering

====================================================
# 10. 🧭 Roadmap de reducción complejidad
====================================================

Fase 1:
Quick wins

Fase 2:
Refactorización estructural

Fase 3:
Simplificación avanzada

====================================================
# 11. 📊 Tabla comparativa
====================================================

| Dimensión | Complejidad | Impacto negocio | Prioridad |
|-----------|-------------|-----------------|-----------|

====================================================
# 12. 🌐 Diagramas Mermaid
====================================================

Genera:
- dependencias
- hotspots
- complejidad distribuida
- flujos críticos
- arquitectura simplificada

====================================================
# 13. 🎯 Conclusión ejecutiva
====================================================

Resume:
- nivel complejidad
- sostenibilidad futura
- urgencia simplificación
- riesgo organizacional
"""

prompt = PromptTemplate(
    input_variables=[
        "architecture_type",
        "tech_stack",
        "num_services",
        "critical_services",
        "dependencies",
        "critical_flows",
        "communication",
        "infrastructure",
        "current_problems",
        "system_description",
        "date"
    ],
    template=template
)

# =========================================================
# UI
# =========================================================

st.title("📊 Evaluador de Complejidad Arquitectónica Global")

st.caption(
    "Calcula complejidad estructural, distribuida y operativa de arquitecturas software"
)

# =========================================================
# INPUTS
# =========================================================

st.markdown("## 📋 Información arquitectura")

col1, col2 = st.columns(2)

with col1:

    architecture_type = st.selectbox(
        "Tipo arquitectura",
        (
            "Monolito",
            "Monolito modular",
            "Microservicios",
            "Event-Driven",
            "Serverless",
            "Híbrida"
        )
    )

    tech_stack = st.text_area(
        "Stack tecnológico",
        placeholder="Python, FastAPI, Kafka, Kubernetes..."
    )

    num_services = st.number_input(
        "Número servicios/módulos",
        min_value=1,
        max_value=1000,
        value=20
    )

    critical_services = st.text_area(
        "Servicios críticos",
        placeholder="""
- payment-service
- auth-service
- inventory-service
"""
    )

    communication = st.text_area(
        "Comunicación",
        placeholder="""
REST síncrono.
Kafka para eventos.
gRPC interno.
"""
    )

with col2:

    dependencies = st.text_area(
        "Dependencias",
        placeholder="""
order-service depende de:
- payment-service
- inventory-service
- notification-service
"""
    )

    critical_flows = st.text_area(
        "Flujos críticos",
        placeholder="""
checkout → payment → inventory → shipping
"""
    )

    infrastructure = st.text_area(
        "Infraestructura",
        placeholder="""
AWS EKS.
Terraform.
Redis Cluster.
"""
    )

    current_problems = st.text_area(
        "Problemas actuales",
        placeholder="""
- coupling elevado
- despliegues lentos
- latencias
- observabilidad limitada
"""
    )

system_description = st.text_area(
    "Descripción sistema",
    height=220,
    placeholder="""
Sistema cloud-native basado en microservicios desplegado en Kubernetes.
"""
)

# =========================================================
# VALIDACIÓN
# =========================================================

missing = []

if not tech_stack:
    missing.append("stack")

if not dependencies:
    missing.append("dependencias")

if not system_description:
    missing.append("descripción")

# =========================================================
# GENERACIÓN
# =========================================================

st.markdown("---")

if st.button(
    "🚀 Evaluar complejidad arquitectónica",
    type="primary",
    disabled=bool(missing)
):

    with st.spinner("Calculando complejidad arquitectónica global..."):

        llm = load_llm()

        formatted_prompt = prompt.format(
            architecture_type=architecture_type,
            tech_stack=tech_stack,
            num_services=num_services,
            critical_services=critical_services if critical_services else "No especificados",
            dependencies=dependencies,
            critical_flows=critical_flows if critical_flows else "No especificados",
            communication=communication if communication else "No especificada",
            infrastructure=infrastructure if infrastructure else "No especificada",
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

    st.success("Evaluación completada")

    st.markdown(result)

    # =====================================================
    # DESCARGAS
    # =====================================================

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="📥 Descargar Markdown",
            data=result,
            file_name="architecture_complexity_report.md",
            mime="text/markdown"
        )

    with col2:
        st.download_button(
            label="📄 Descargar TXT",
            data=result,
            file_name="architecture_complexity_report.txt",
            mime="text/plain"
        )

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 📊 Evaluación incluida")

    st.write("✔ Complejidad estructural")
    st.write("✔ Complejidad distribuida")
    st.write("✔ Coupling analysis")
    st.write("✔ Hotspots")
    st.write("✔ SPOFs")
    st.write("✔ Cognitive load")
    st.write("✔ Scalability")
    st.write("✔ Organizational complexity")
    st.write("✔ Governance")
    st.write("✔ Mermaid diagrams")

    st.markdown("---")

    st.markdown("## ⚙️ Stack")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- LangChain")
    st.write("- Ollama")
    st.write("- Llama3")

    st.markdown("---")

    st.caption("AI Architecture Complexity Analysis Platform")