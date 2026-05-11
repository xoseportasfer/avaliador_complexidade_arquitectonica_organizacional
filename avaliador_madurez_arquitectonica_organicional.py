import streamlit as st
from langchain.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from datetime import datetime

# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="Evaluador de Madurez Arquitectónica Organizacional",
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
Actúa como un Enterprise Architect y Principal Platform Engineer especializado en:
- Enterprise Architecture
- DevOps
- Cloud Adoption
- Platform Engineering
- Microservices Maturity
- Architecture Governance
- SRE
- Cloud-Native Transformation
- Organizational Scalability
- Software Delivery Performance
- Team Topologies
- Architecture Evolution

NO repitas el prompt.
NO copies instrucciones.
Devuelve únicamente el informe final.

====================================================
CONTEXTO ORGANIZACIONAL
====================================================

Tipo organización:
{organization_type}

Tamaño empresa:
{company_size}

Número equipos:
{num_teams}

Stack tecnológico:
{tech_stack}

Infraestructura:
{infrastructure}

Arquitectura actual:
{architecture}

Prácticas DevOps:
{devops}

Cloud adoption:
{cloud_adoption}

Gobierno arquitectónico:
{governance}

Problemas actuales:
{current_problems}

Objetivos:
{business_goals}

====================================================
OBJETIVO
====================================================

Evalúa la madurez arquitectónica organizacional.

Analiza:
- DevOps maturity
- cloud maturity
- microservices maturity
- architecture governance
- observability
- platform engineering
- resiliencia organizacional
- delivery performance
- autonomía equipos
- escalabilidad organizacional

====================================================
RESPUESTA ESPERADA
====================================================

# 🏛️ Organizational Architecture Maturity Report

Fecha:
{date}

====================================================
# 1. 📊 Score global de madurez
====================================================

Genera:
- score 0-100
- nivel:
  - Initial
  - Emerging
  - Intermediate
  - Advanced
  - Elite

Incluye explicación.

====================================================
# 2. 🧠 Evaluación por dimensiones
====================================================

Evalúa:
- DevOps
- Cloud Adoption
- Microservices
- Governance
- Observability
- Security
- Platform Engineering
- CI/CD
- Team Autonomy
- Reliability Engineering

Genera tabla:

| Dimensión | Score | Nivel | Riesgo |

====================================================
# 3. 🚀 DevOps Maturity
====================================================

Evalúa:
- CI/CD
- automatización
- testing
- deployment frequency
- rollback
- GitOps
- IaC

====================================================
# 4. ☁️ Cloud Adoption Maturity
====================================================

Analiza:
- cloud-native
- autoscaling
- containers
- Kubernetes
- serverless
- multi-cloud
- resiliencia cloud

====================================================
# 5. 🧩 Microservices Maturity
====================================================

Evalúa:
- bounded contexts
- independencia despliegue
- ownership
- event-driven
- shared databases
- coupling
- observabilidad

====================================================
# 6. 🏛️ Architecture Governance
====================================================

Analiza:
- ADRs
- estándares
- governance boards
- arquitectura evolutiva
- control deuda técnica
- revisiones arquitectónicas

====================================================
# 7. 📊 Observability & SRE
====================================================

Evalúa:
- métricas
- logs
- tracing
- SLIs/SLOs
- incident management
- on-call
- error budgets

====================================================
# 8. 👥 Madurez organizacional
====================================================

Analiza:
- Team Topologies
- ownership
- Conway’s Law
- colaboración
- autonomía
- onboarding

====================================================
# 9. 🚨 Riesgos organizacionales
====================================================

Detecta:
- silos
- dependencias entre equipos
- SPOFs humanos
- baja autonomía
- deuda organizacional
- knowledge concentration

====================================================
# 10. 🛠️ Gaps críticos
====================================================

Identifica:
- top problemas
- impacto
- urgencia
- coste técnico y organizacional

====================================================
# 11. 🧭 Roadmap de mejora
====================================================

Fase 1:
Quick wins

Fase 2:
Transformación estructural

Fase 3:
Escalado enterprise

====================================================
# 12. 📈 KPIs recomendados
====================================================

Incluye:
- deployment frequency
- lead time
- MTTR
- change failure rate
- availability
- SLO compliance

====================================================
# 13. 🌐 Diagramas Mermaid
====================================================

Genera:
- estructura organizacional
- ownership
- governance flow
- DevOps pipeline
- arquitectura evolutiva

====================================================
# 14. 🎯 Conclusión ejecutiva
====================================================

Resume:
- estado madurez
- riesgos futuros
- capacidad escalado
- urgencia transformación
"""

prompt = PromptTemplate(
    input_variables=[
        "organization_type",
        "company_size",
        "num_teams",
        "tech_stack",
        "infrastructure",
        "architecture",
        "devops",
        "cloud_adoption",
        "governance",
        "current_problems",
        "business_goals",
        "date"
    ],
    template=template
)

# =========================================================
# UI
# =========================================================

st.title("🏛️ Evaluador de Madurez Arquitectónica Organizacional")

st.caption(
    "Evalúa DevOps, cloud maturity, governance y madurez arquitectónica enterprise"
)

# =========================================================
# INPUTS
# =========================================================

st.markdown("## 📋 Información organizacional")

col1, col2 = st.columns(2)

with col1:

    organization_type = st.selectbox(
        "Tipo organización",
        (
            "Startup",
            "Scale-up",
            "Enterprise",
            "Consultora",
            "Fintech",
            "SaaS",
            "Industrial"
        )
    )

    company_size = st.selectbox(
        "Tamaño empresa",
        (
            "1-10",
            "10-50",
            "50-200",
            "200-1000",
            "1000+"
        )
    )

    num_teams = st.number_input(
        "Número equipos tecnológicos",
        min_value=1,
        max_value=500,
        value=8
    )

    tech_stack = st.text_area(
        "Stack tecnológico",
        placeholder="Python, FastAPI, Kubernetes, AWS..."
    )

    infrastructure = st.text_area(
        "Infraestructura",
        placeholder="AWS EKS, Terraform, Docker..."
    )

    architecture = st.text_area(
        "Arquitectura actual",
        placeholder="""
Microservicios parcialmente desacoplados.
REST síncrono.
Kafka para eventos.
"""
    )

with col2:

    devops = st.text_area(
        "Prácticas DevOps",
        placeholder="""
GitHub Actions.
Terraform.
CI/CD parcial.
"""
    )

    cloud_adoption = st.text_area(
        "Cloud adoption",
        placeholder="""
AWS cloud-native.
Kubernetes.
Autoscaling parcial.
"""
    )

    governance = st.text_area(
        "Gobierno arquitectónico",
        placeholder="""
ADRs manuales.
Sin architecture board formal.
"""
    )

    current_problems = st.text_area(
        "Problemas actuales",
        placeholder="""
- despliegues lentos
- coupling
- deuda técnica
- observabilidad limitada
"""
    )

business_goals = st.text_area(
    "Objetivos organizacionales",
    height=180,
    placeholder="""
Escalar plataforma y equipos.
Reducir MTTR.
Mejorar autonomía.
"""
)

# =========================================================
# VALIDACIÓN
# =========================================================

missing = []

if not tech_stack:
    missing.append("stack")

if not architecture:
    missing.append("arquitectura")

if not business_goals:
    missing.append("objetivos")

# =========================================================
# GENERACIÓN
# =========================================================

st.markdown("---")

if st.button(
    "🚀 Evaluar madurez organizacional",
    type="primary",
    disabled=bool(missing)
):

    with st.spinner("Analizando madurez arquitectónica organizacional..."):

        llm = load_llm()

        formatted_prompt = prompt.format(
            organization_type=organization_type,
            company_size=company_size,
            num_teams=num_teams,
            tech_stack=tech_stack,
            infrastructure=infrastructure if infrastructure else "No especificada",
            architecture=architecture,
            devops=devops if devops else "No especificado",
            cloud_adoption=cloud_adoption if cloud_adoption else "No especificado",
            governance=governance if governance else "No especificado",
            current_problems=current_problems if current_problems else "No especificados",
            business_goals=business_goals,
            date=datetime.now().strftime("%d/%m/%Y")
        )

        response = llm.invoke([
            HumanMessage(content=formatted_prompt)
        ])

        result = response.content.strip()

        # Anti prompt echo
        if "CONTEXTO ORGANIZACIONAL" in result:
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
            file_name="organizational_architecture_maturity.md",
            mime="text/markdown"
        )

    with col2:
        st.download_button(
            label="📄 Descargar TXT",
            data=result,
            file_name="organizational_architecture_maturity.txt",
            mime="text/plain"
        )

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🏛️ Evaluación incluida")

    st.write("✔ DevOps maturity")
    st.write("✔ Cloud adoption")
    st.write("✔ Governance")
    st.write("✔ SRE")
    st.write("✔ Platform Engineering")
    st.write("✔ Team autonomy")
    st.write("✔ CI/CD")
    st.write("✔ Observability")
    st.write("✔ Organizational scalability")
    st.write("✔ Mermaid diagrams")

    st.markdown("---")

    st.markdown("## ⚙️ Stack")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- LangChain")
    st.write("- Ollama")
    st.write("- Llama3")

    st.markdown("---")

    st.caption("AI Organizational Architecture Maturity Platform")