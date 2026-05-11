import streamlit as st
from langchain.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from datetime import datetime

# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="Evaluador de Rendimiento Arquitectónico",
    page_icon="⚡",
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
Actúa como un Principal Performance & Distributed Systems Architect especializado en:
- Performance Engineering
- System Design
- Scalability
- Database Optimization
- Caching Strategies
- Queue Systems
- Network Optimization
- CPU/Memory Profiling
- Microservices Architecture
- Cloud-Native Systems
- Observability (Metrics/Tracing/Logs)
- Bottleneck Analysis

NO repitas el prompt.
NO copies instrucciones.
Devuelve únicamente el informe final.

====================================================
CONTEXTO DEL SISTEMA
====================================================

Arquitectura:
{architecture_type}

Stack tecnológico:
{tech_stack}

Servicios:
{services}

Base de datos:
{databases}

Caching:
{caching}

Colas / eventos:
{queues}

Comunicación:
{communication}

Infraestructura:
{infrastructure}

Problemas actuales:
{current_problems}

Carga esperada:
{load_expectations}

Descripción sistema:
{system_description}

====================================================
OBJETIVO
====================================================

Identifica cuellos de botella arquitectónicos en:

- Base de datos
- Red
- Caching
- Colas / mensajería
- Sincronización entre servicios
- CPU hotspots
- Memory hotspots
- I/O bottlenecks

====================================================
RESPUESTA ESPERADA
====================================================

# ⚡ Architectural Performance Evaluation Report

Fecha:
{date}

====================================================
# 1. 📊 Score global de rendimiento
====================================================

Genera:
- score 0-100
- nivel: Bajo / Medio / Alto / Crítico
- principales limitaciones

====================================================
# 2. 🔥 Cuellos de botella críticos
====================================================

Identifica:
- DB bottlenecks
- N+1 queries
- locking
- hot partitions
- sync calls
- slow APIs
- memory leaks
- CPU spikes

====================================================
# 3. 🗄️ Base de datos
====================================================

Evalúa:
- indexing
- query performance
- replication
- sharding
- connection pooling
- contention

====================================================
# 4. 🌐 Red y comunicación
====================================================

Analiza:
- latencia entre servicios
- REST overhead
- chatty communication
- retries storms
- payload size
- serialization cost

====================================================
# 5. ⚡ Caching strategy
====================================================

Evalúa:
- cache hit ratio
- Redis usage
- cache invalidation
- stale data
- distributed cache issues

====================================================
# 6. 📦 Colas y eventos
====================================================

Analiza:
- Kafka / RabbitMQ throughput
- consumer lag
- backpressure
- queue saturation
- event storms

====================================================
# 7. 🧠 CPU y memoria
====================================================

Detecta:
- CPU hotspots
- memory leaks
- GC pressure
- thread contention
- blocking operations

====================================================
# 8. 🚨 Riesgos críticos
====================================================

Identifica:
- SPOFs
- cascading failures
- overload scenarios
- slow dependency chains

====================================================
# 9. 📈 Escalabilidad
====================================================

Evalúa:
- horizontal scaling
- autoscaling
- throughput limits
- bottleneck amplification

====================================================
# 10. 🛠️ Recomendaciones de optimización
====================================================

Propón:
- caching improvements
- DB tuning
- async processing
- event-driven migration
- batching
- connection pooling
- CDN usage

====================================================
# 11. 📊 Tabla de cuellos de botella
====================================================

| Área | Problema | Impacto | Severidad | Solución |

====================================================
# 12. 🧭 Roadmap de mejora
====================================================

Fase 1:
Quick wins

Fase 2:
Optimización estructural

Fase 3:
Escalabilidad avanzada

====================================================
# 13. 🌐 Diagramas Mermaid
====================================================

Genera:
- flujo de rendimiento
- bottlenecks
- DB interactions
- cache flow
- optimized architecture

====================================================
# 14. 🎯 Conclusión ejecutiva
====================================================

Resumen:
- estado performance
- riesgos futuros
- impacto negocio
- urgencia optimización
"""

prompt = PromptTemplate(
    input_variables=[
        "architecture_type",
        "tech_stack",
        "services",
        "databases",
        "caching",
        "queues",
        "communication",
        "infrastructure",
        "current_problems",
        "load_expectations",
        "system_description",
        "date"
    ],
    template=template
)

# =========================================================
# UI
# =========================================================

st.title("⚡ Evaluador de Rendimiento Arquitectónico")

st.caption(
    "Detecta cuellos de botella en DB, red, caching, colas y CPU/memoria"
)

# =========================================================
# INPUTS
# =========================================================

st.markdown("## 📋 Información del sistema")

col1, col2 = st.columns(2)

with col1:

    architecture_type = st.selectbox(
        "Arquitectura",
        (
            "Monolito",
            "Microservicios",
            "Event-Driven",
            "Serverless",
            "Híbrida"
        )
    )

    tech_stack = st.text_area(
        "Stack tecnológico",
        placeholder="Python, FastAPI, PostgreSQL, Redis, Kafka..."
    )

    services = st.text_area(
        "Servicios",
        placeholder="""
- order-service
- payment-service
- inventory-service
"""
    )

    databases = st.text_area(
        "Base de datos",
        placeholder="""
PostgreSQL principal.
Redis cache.
"""
    )

    caching = st.text_area(
        "Caching",
        placeholder="Redis cache distribuido"
    )

with col2:

    queues = st.text_area(
        "Colas / eventos",
        placeholder="Kafka topics para eventos"
    )

    communication = st.text_area(
        "Comunicación",
        placeholder="REST síncrono entre servicios"
    )

    infrastructure = st.text_area(
        "Infraestructura",
        placeholder="AWS EKS, autoscaling, load balancer"
    )

    current_problems = st.text_area(
        "Problemas actuales",
        placeholder="""
- latencia alta
- DB lenta
- timeouts
- CPU spikes
"""
    )

load_expectations = st.text_area(
    "Carga esperada",
    placeholder="100k req/min, alta concurrencia"
)

system_description = st.text_area(
    "Descripción sistema",
    height=220,
    placeholder="""
Sistema distribuido cloud-native con microservicios en AWS.
"""
)

# =========================================================
# VALIDACIÓN
# =========================================================

missing = []

if not tech_stack:
    missing.append("stack")

if not system_description:
    missing.append("descripción")

# =========================================================
# GENERACIÓN
# =========================================================

st.markdown("---")

if st.button(
    "🚀 Analizar rendimiento arquitectónico",
    type="primary",
    disabled=bool(missing)
):

    with st.spinner("Analizando cuellos de botella..."):

        llm = load_llm()

        formatted_prompt = prompt.format(
            architecture_type=architecture_type,
            tech_stack=tech_stack,
            services=services,
            databases=databases,
            caching=caching,
            queues=queues,
            communication=communication,
            infrastructure=infrastructure,
            current_problems=current_problems,
            load_expectations=load_expectations,
            system_description=system_description,
            date=datetime.now().strftime("%d/%m/%Y")
        )

        response = llm.invoke([
            HumanMessage(content=formatted_prompt)
        ])

        result = response.content.strip()

        # anti echo
        if "CONTEXTO DEL SISTEMA" in result:
            response = llm.invoke([
                HumanMessage(
                    content="Devuelve solo el informe final sin repetir instrucciones."
                )
            ])
            result = response.content

    st.success("Análisis completado")

    st.markdown(result)

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            "📥 Descargar Markdown",
            result,
            file_name="performance_report.md",
            mime="text/markdown"
        )

    with col2:
        st.download_button(
            "📄 Descargar TXT",
            result,
            file_name="performance_report.txt",
            mime="text/plain"
        )

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## ⚡ Evaluación incluida")

    st.write("✔ DB bottlenecks")
    st.write("✔ Network latency")
    st.write("✔ Cache efficiency")
    st.write("✔ Queue throughput")
    st.write("✔ CPU hotspots")
    st.write("✔ Memory leaks")
    st.write("✔ Scaling limits")
    st.write("✔ I/O issues")
    st.write("✔ Mermaid diagrams")

    st.markdown("---")

    st.markdown("## ⚙️ Stack")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- LangChain")
    st.write("- Ollama")

    st.caption("AI Performance Architecture Analyzer")