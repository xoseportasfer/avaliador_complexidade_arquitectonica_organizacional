import streamlit as st
from langchain.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from datetime import datetime

# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="Evaluador de Consistencia Distribuida",
    page_icon="🗄️",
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
Actúa como un Distributed Systems Architect especializado en:
- Distributed Systems
- Data Consistency
- Eventual Consistency
- Strong Consistency
- CAP Theorem
- CQRS
- Event Sourcing
- Sagas
- Kafka
- Distributed Transactions
- Conflict Resolution
- Replication
- Cloud-Native Architecture

NO repitas el prompt.
NO copies las instrucciones.
Devuelve únicamente el informe final.

====================================================
CONTEXTO DEL SISTEMA
====================================================

Tipo de arquitectura:
{architecture_type}

Stack tecnológico:
{tech_stack}

Bases de datos:
{databases}

Mensajería y eventos:
{messaging}

Descripción del sistema:
{system_description}

Flujos de datos:
{data_flows}

Problemas observados:
{current_problems}

Requisitos de consistencia:
{consistency_requirements}

====================================================
OBJETIVO
====================================================

Analiza los problemas de consistencia de datos
en el sistema distribuido.

Evalúa:
- eventual consistency
- strong consistency
- sincronización
- conflictos
- transacciones distribuidas
- replicación
- latencia
- integridad de datos

====================================================
RESPUESTA ESPERADA
====================================================

# 🗄️ Distributed Data Consistency Report

Fecha:
{date}

====================================================
# 1. 📊 Evaluación global de consistencia
====================================================

Genera:
- score 0-100
- nivel de riesgo
- estabilidad actual

====================================================
# 2. 🔥 Problemas críticos detectados
====================================================

Identifica:
- inconsistencias
- race conditions
- stale reads
- conflictos
- pérdidas de eventos
- duplicados

====================================================
# 3. ⚖️ Strong vs Eventual Consistency
====================================================

Evalúa:
- qué módulos necesitan strong consistency
- qué módulos pueden usar eventual consistency
- riesgos asociados

Genera tabla:
| Servicio | Tipo recomendado | Justificación |

====================================================
# 4. 🔄 Flujos de sincronización
====================================================

Analiza:
- sincronización entre servicios
- replicación
- propagación eventos
- orden de eventos
- retries

====================================================
# 5. 🚨 Riesgos distribuidos
====================================================

Detecta:
- split brain
- duplicated events
- out-of-order events
- dead letters
- distributed locks
- write conflicts

====================================================
# 6. 🧩 Estrategias de resolución de conflictos
====================================================

Propón:
- last write wins
- optimistic locking
- vector clocks
- CRDTs
- merge strategies

====================================================
# 7. 🛠️ Estrategias recomendadas
====================================================

Incluye:
- Saga pattern
- Outbox pattern
- CDC
- CQRS
- Event sourcing
- idempotency
- retry/backoff

====================================================
# 8. 📈 Riesgos de escalabilidad
====================================================

Evalúa:
- replicación DB
- throughput eventos
- cuellos de botella
- límites de sincronización

====================================================
# 9. ☁️ Recomendaciones cloud-native
====================================================

Incluye:
- Kafka
- Redis Streams
- DynamoDB
- PostgreSQL replication
- Debezium
- Kubernetes

====================================================
# 10. 📊 Tabla de scoring
====================================================

| Categoría | Score | Riesgo |
|-----------|-------|--------|

Categorías:
- Consistencia
- Disponibilidad
- Integridad
- Escalabilidad
- Resiliencia
- Latencia
- Observabilidad

====================================================
# 11. 🧭 Roadmap de mejora
====================================================

Fase 1:
Quick wins

Fase 2:
Refactor distribuido

Fase 3:
Arquitectura avanzada

====================================================
# 12. 🌐 Diagramas Mermaid
====================================================

Genera:
- flujos de eventos
- sincronización
- replicación
- resolución conflictos
- sagas

====================================================
# 13. 🎯 Conclusión ejecutiva
====================================================

Resume:
- nivel de riesgo
- urgencia
- impacto negocio
- prioridades
"""

prompt = PromptTemplate(
    input_variables=[
        "architecture_type",
        "tech_stack",
        "databases",
        "messaging",
        "system_description",
        "data_flows",
        "current_problems",
        "consistency_requirements",
        "date"
    ],
    template=template
)

# =========================================================
# UI
# =========================================================

st.title("🗄️ Evaluador de Consistencia en Sistemas Distribuidos")

st.caption(
    "Analiza sincronización, consistencia, conflictos y flujos de datos distribuidos"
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
            "Microservicios",
            "Event-Driven",
            "Monolito modular",
            "CQRS/Event Sourcing",
            "Híbrida"
        )
    )

    tech_stack = st.text_area(
        "Stack tecnológico",
        placeholder="Python, FastAPI, Kafka, PostgreSQL..."
    )

    databases = st.text_area(
        "Bases de datos",
        placeholder="""
- PostgreSQL
- Redis
- MongoDB
- DynamoDB
"""
    )

    messaging = st.text_area(
        "Mensajería y eventos",
        placeholder="""
Kafka para eventos.
RabbitMQ para colas internas.
"""
    )

with col2:

    data_flows = st.text_area(
        "Flujos de datos",
        placeholder="""
order-service publica eventos.
inventory-service consume eventos.
payment-service sincroniza estado.
"""
    )

    current_problems = st.text_area(
        "Problemas observados",
        placeholder="""
- inconsistencias stock
- eventos duplicados
- stale reads
- race conditions
"""
    )

    consistency_requirements = st.text_area(
        "Requisitos de consistencia",
        placeholder="""
Pagos requieren strong consistency.
Analytics puede usar eventual consistency.
"""
    )

system_description = st.text_area(
    "Descripción del sistema",
    height=220,
    placeholder="""
Sistema distribuido basado en microservicios y Kafka desplegado en AWS.
"""
)

# =========================================================
# VALIDACIÓN
# =========================================================

missing = []

if not tech_stack:
    missing.append("stack tecnológico")

if not databases:
    missing.append("bases de datos")

if not system_description:
    missing.append("descripción sistema")

# =========================================================
# GENERACIÓN
# =========================================================

st.markdown("---")

if st.button(
    "🚀 Analizar consistencia distribuida",
    type="primary",
    disabled=bool(missing)
):

    with st.spinner("Analizando consistencia y sincronización distribuida..."):

        llm = load_llm()

        formatted_prompt = prompt.format(
            architecture_type=architecture_type,
            tech_stack=tech_stack,
            databases=databases,
            messaging=messaging if messaging else "No especificado",
            system_description=system_description,
            data_flows=data_flows if data_flows else "No especificados",
            current_problems=current_problems if current_problems else "No especificados",
            consistency_requirements=consistency_requirements if consistency_requirements else "No definidos",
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
            file_name="distributed_consistency_report.md",
            mime="text/markdown"
        )

    with col2:
        st.download_button(
            label="📄 Descargar TXT",
            data=result,
            file_name="distributed_consistency_report.txt",
            mime="text/plain"
        )

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🗄️ Evaluación incluida")

    st.write("✔ Strong consistency")
    st.write("✔ Eventual consistency")
    st.write("✔ Sagas")
    st.write("✔ CQRS")
    st.write("✔ Event sourcing")
    st.write("✔ Conflict resolution")
    st.write("✔ Distributed transactions")
    st.write("✔ Replication")
    st.write("✔ Kafka / Streams")
    st.write("✔ Mermaid diagrams")

    st.markdown("---")

    st.markdown("## ⚙️ Stack")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- LangChain")
    st.write("- Ollama")
    st.write("- Llama3")

    st.markdown("---")

    st.caption("AI Distributed Consistency Analysis Platform")