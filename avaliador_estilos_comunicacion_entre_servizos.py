import streamlit as st
from langchain.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from datetime import datetime

# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="Evaluador de Comunicación entre Servicios",
    page_icon="🔄",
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
Actúa como un Principal Distributed Systems Architect especializado en:
- Microservices Communication
- REST APIs
- RPC / gRPC
- Event-Driven Architecture
- Kafka / Streaming
- CQRS
- Service Mesh
- Distributed Systems
- Scalability
- Reliability
- Cloud-Native Architecture
- Event Streaming
- Integration Patterns

NO repitas el prompt.
NO copies instrucciones.
Devuelve únicamente el informe técnico final.

====================================================
CONTEXTO DEL SISTEMA
====================================================

Tipo arquitectura:
{architecture_type}

Stack tecnológico:
{tech_stack}

Servicios/módulos:
{services}

Patrones comunicación:
{communication_patterns}

Mensajería/eventos:
{messaging}

Problemas actuales:
{current_problems}

Escalabilidad esperada:
{scalability}

Descripción sistema:
{system_description}

====================================================
OBJETIVO
====================================================

Evalúa si la arquitectura utiliza correctamente:
- REST
- RPC/gRPC
- eventos
- streaming
- colas
- comunicación síncrona/asíncrona

Detecta:
- coupling excesivo
- latencias
- chatty communication
- bottlenecks
- SPOFs
- malas prácticas integración

====================================================
RESPUESTA ESPERADA
====================================================

# 🔄 Service Communication Architecture Report

Fecha:
{date}

====================================================
# 1. 📊 Evaluación global
====================================================

Genera:
- score global 0-100
- nivel madurez
- resiliencia comunicación
- complejidad integración

====================================================
# 2. 🔥 Problemas críticos detectados
====================================================

Identifica:
- REST excesivo
- sync overuse
- event abuse
- coupling
- latency chains
- orchestration problems
- blocking dependencies

====================================================
# 3. 🌐 Evaluación REST APIs
====================================================

Analiza:
- diseño APIs
- granularidad
- versionado
- idempotencia
- latencia
- REST anti-patterns

====================================================
# 4. ⚡ Evaluación RPC / gRPC
====================================================

Evalúa:
- comunicación low-latency
- internal APIs
- binary protocols
- performance
- streaming gRPC

====================================================
# 5. 📡 Evaluación Event-Driven
====================================================

Analiza:
- eventos dominio
- desacoplamiento
- eventual consistency
- ordering
- retries
- dead letters

====================================================
# 6. 🌊 Evaluación Streaming
====================================================

Evalúa:
- Kafka
- event streams
- throughput
- replay
- partitioning
- consumer groups

====================================================
# 7. 🚨 Riesgos arquitectónicos
====================================================

Detecta:
- SPOFs
- fan-out excesivo
- dependency chains
- synchronous bottlenecks
- event storms
- distributed monolith

====================================================
# 8. 📈 Escalabilidad comunicación
====================================================

Analiza:
- horizontal scaling
- backpressure
- throughput
- async scalability
- message durability

====================================================
# 9. 🛠️ Recomendaciones
====================================================

Propón:
- migraciones REST → eventos
- uso gRPC
- colas
- streaming
- Saga patterns
- Outbox pattern
- Service Mesh

====================================================
# 10. 📊 Tabla comparativa
====================================================

| Comunicación | Estado | Riesgo | Recomendación |
|--------------|--------|--------|----------------|

Tipos:
- REST
- RPC
- Eventos
- Streaming
- Colas

====================================================
# 11. 🧭 Roadmap optimización
====================================================

Fase 1:
Quick wins

Fase 2:
Desacoplamiento

Fase 3:
Arquitectura distribuida avanzada

====================================================
# 12. 🌐 Diagramas Mermaid
====================================================

Genera:
- comunicación actual
- dependency chains
- event flows
- arquitectura optimizada
- migración async

====================================================
# 13. 🎯 Conclusión ejecutiva
====================================================

Resume:
- estado integración
- riesgos futuros
- capacidad escalado
- urgencia optimización
"""

prompt = PromptTemplate(
    input_variables=[
        "architecture_type",
        "tech_stack",
        "services",
        "communication_patterns",
        "messaging",
        "current_problems",
        "scalability",
        "system_description",
        "date"
    ],
    template=template
)

# =========================================================
# UI
# =========================================================

st.title("🔄 Evaluador de Estilos de Comunicación entre Servicios")

st.caption(
    "Analiza REST, RPC, eventos, streaming y comunicación distribuida"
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
            "Microservicios",
            "Event-Driven",
            "Monolito modular",
            "Serverless",
            "Híbrida"
        )
    )

    tech_stack = st.text_area(
        "Stack tecnológico",
        placeholder="Python, FastAPI, Kafka, gRPC, Redis..."
    )

    services = st.text_area(
        "Servicios/módulos",
        placeholder="""
- auth-service
- order-service
- payment-service
- inventory-service
"""
    )

    communication_patterns = st.text_area(
        "Patrones comunicación",
        placeholder="""
REST síncrono entre servicios.
gRPC interno para inventory.
Kafka para analytics.
"""
    )

with col2:

    messaging = st.text_area(
        "Mensajería / streaming",
        placeholder="""
Kafka.
RabbitMQ.
Redis Streams.
"""
    )

    current_problems = st.text_area(
        "Problemas actuales",
        placeholder="""
- latencias
- timeouts
- coupling
- retry storms
- dependency chains
"""
    )

    scalability = st.text_area(
        "Escalabilidad esperada",
        placeholder="""
500k usuarios concurrentes.
Alto throughput eventos.
"""
    )

system_description = st.text_area(
    "Descripción sistema",
    height=220,
    placeholder="""
Sistema distribuido cloud-native desplegado en Kubernetes y AWS.
"""
)

# =========================================================
# VALIDACIÓN
# =========================================================

missing = []

if not tech_stack:
    missing.append("stack")

if not communication_patterns:
    missing.append("comunicación")

if not system_description:
    missing.append("descripción sistema")

# =========================================================
# GENERACIÓN
# =========================================================

st.markdown("---")

if st.button(
    "🚀 Analizar comunicación distribuida",
    type="primary",
    disabled=bool(missing)
):

    with st.spinner("Analizando estilos de comunicación..."):

        llm = load_llm()

        formatted_prompt = prompt.format(
            architecture_type=architecture_type,
            tech_stack=tech_stack,
            services=services if services else "No especificados",
            communication_patterns=communication_patterns,
            messaging=messaging if messaging else "No especificado",
            current_problems=current_problems if current_problems else "No especificados",
            scalability=scalability if scalability else "No especificada",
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
            file_name="service_communication_report.md",
            mime="text/markdown"
        )

    with col2:
        st.download_button(
            label="📄 Descargar TXT",
            data=result,
            file_name="service_communication_report.txt",
            mime="text/plain"
        )

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🔄 Evaluación incluida")

    st.write("✔ REST APIs")
    st.write("✔ RPC / gRPC")
    st.write("✔ Event-Driven")
    st.write("✔ Kafka / Streaming")
    st.write("✔ Service Mesh")
    st.write("✔ Sagas")
    st.write("✔ Async communication")
    st.write("✔ Scalability")
    st.write("✔ Distributed bottlenecks")
    st.write("✔ Mermaid diagrams")

    st.markdown("---")

    st.markdown("## ⚙️ Stack")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- LangChain")
    st.write("- Ollama")
    st.write("- Llama3")

    st.markdown("---")

    st.caption("AI Distributed Communication Analysis Platform")