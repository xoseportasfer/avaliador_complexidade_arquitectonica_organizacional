import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from datetime import datetime

# =========================================================
# LLM
# =========================================================

def load_llm():
    return ChatOllama(
        model="mistral",
        temperature=0.2
    )

# =========================================================
# PROMPT
# =========================================================

template = template = """
Actúa como un Principal Security Architect senior especializado en:
- Zero Trust
- OAuth2/OIDC
- IAM
- OWASP
- Kubernetes Security
- Cloud Security
- DevSecOps

NO repitas el enunciado.
NO copies el contexto recibido.
NO expliques lo que vas a hacer.
Devuelve SOLO el informe final.

=================================================
CONTEXTO DEL SISTEMA
=================================================

Tipo de sistema:
{system_type}

Sector:
{sector}

Stack tecnológico:
{tech_stack}

Infraestructura:
{infrastructure}

Usuarios:
{users}

Compliance:
{compliance}

Riesgos actuales:
{current_risks}

Descripción:
{system_description}

=================================================
RESPUESTA
=================================================

Genera un informe profesional y detallado con:

# 🔐 Arquitectura de autenticación
- OAuth2/OIDC
- JWT
- MFA
- SSO
- expiración tokens
- refresh tokens

# 👥 IAM y autorización
- RBAC
- ABAC
- least privilege
- IAM cloud

# 🔑 Gestión de secretos
- Vault / Secrets Manager
- rotación
- runtime injection
- Kubernetes secrets

# 🌐 Seguridad API
- WAF
- API Gateway
- rate limiting
- CORS
- protección XSS/CSRF/SSRF

# ☁️ Seguridad cloud
- VPC
- subnets
- cifrado
- backups

# ⚠️ Threat Modeling
Tabla:
| Amenaza | Impacto | Mitigación |

# 🧪 DevSecOps
- SAST
- DAST
- image scanning
- SBOM
- secret scanning

# 📊 Logging y auditoría
- SIEM
- audit logs
- retención

# 🧠 Zero Trust
- autenticación continua
- segmentación
- mTLS

# 🚨 Incident Response
- detección
- contención
- recuperación

# 📋 Checklist pre-producción

# 🧭 Roadmap
Fase 1
Fase 2
Fase 3

# 🌐 Diagramas Mermaid
Incluye diagramas Mermaid reales.
"""

prompt = PromptTemplate(
    input_variables=[
        "system_type",
        "sector",
        "tech_stack",
        "infrastructure",
        "users",
        "system_description",
        "compliance",
        "current_risks",
        "date"
    ],
    template=template,
)

# =========================================================
# STREAMLIT UI
# =========================================================

st.set_page_config(
    page_title="Security Architecture Designer",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 Diseñador de Arquitectura de Seguridad")

st.caption(
    "Diseña arquitecturas de seguridad enterprise con Zero Trust, IAM y OWASP"
)

# =========================================================
# INPUTS
# =========================================================

st.markdown("## 📋 Contexto del sistema")

col1, col2 = st.columns(2)

with col1:

    system_type = st.selectbox(
        "Tipo de sistema",
        (
            "Microservicios",
            "Monolito",
            "Event-driven",
            "Serverless",
            "Híbrido"
        )
    )

    sector = st.selectbox(
        "Sector",
        (
            "Fintech",
            "Healthcare",
            "E-commerce",
            "SaaS",
            "Telecom",
            "Industrial",
            "Otro"
        )
    )

    tech_stack = st.text_area(
        "Stack tecnológico",
        placeholder="Python, FastAPI, PostgreSQL, Redis, Kubernetes..."
    )

    infrastructure = st.text_area(
        "Infraestructura / Cloud",
        placeholder="AWS EKS, Docker, Terraform, CloudFront..."
    )

with col2:

    users = st.text_area(
        "Usuarios y tipos de clientes",
        placeholder="""
- usuarios finales
- administradores
- partners
- APIs externas
"""
    )

    compliance = st.multiselect(
        "Compliance requerido",
        (
            "GDPR",
            "PCI DSS",
            "SOC2",
            "ISO27001",
            "HIPAA",
            "NIS2"
        )
    )

    current_risks = st.text_area(
        "Riesgos actuales",
        placeholder="""
- secretos hardcodeados
- falta MFA
- exceso de permisos IAM
"""
    )

system_description = st.text_area(
    "Descripción del sistema",
    height=180,
    placeholder="""
Sistema e-commerce basado en microservicios desplegado en AWS.
"""
)

# =========================================================
# VALIDACIONES
# =========================================================

missing = []

if not tech_stack:
    missing.append("stack tecnológico")

if not infrastructure:
    missing.append("infraestructura")

if not system_description:
    missing.append("descripción del sistema")

# =========================================================
# GENERACIÓN
# =========================================================

st.markdown("---")

if st.button(
    "🚀 Diseñar arquitectura de seguridad",
    type="primary",
    disabled=bool(missing)
):

    with st.spinner("Diseñando arquitectura Zero Trust..."):

        llm = load_llm()

        formatted_prompt = prompt.format(
            system_type=system_type,
            sector=sector,
            tech_stack=tech_stack,
            infrastructure=infrastructure,
            users=users if users else "Usuarios estándar",
            system_description=system_description,
            compliance=", ".join(compliance)
            if compliance
            else "Sin compliance específico",
            current_risks=current_risks
            if current_risks
            else "Sin riesgos reportados",
            date=datetime.now().strftime("%d/%m/%Y")
        )

        response = llm.invoke([
            HumanMessage(content=formatted_prompt)
        ])

        result = response.content

    st.success("Arquitectura de seguridad generada")

    st.markdown(result)

    # =====================================================
    # DESCARGAS
    # =====================================================

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="📥 Descargar Markdown",
            data=result,
            file_name="security_architecture.md",
            mime="text/markdown"
        )

    with col2:
        st.download_button(
            label="📄 Descargar TXT",
            data=result,
            file_name="security_architecture.txt",
            mime="text/plain"
        )

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🔐 Security Coverage")

    st.write("✔ OAuth2 / OIDC")
    st.write("✔ Zero Trust")
    st.write("✔ IAM")
    st.write("✔ Secrets Management")
    st.write("✔ OWASP Top 10")
    st.write("✔ Threat Modeling")
    st.write("✔ API Security")
    st.write("✔ DevSecOps")
    st.write("✔ Kubernetes Security")
    st.write("✔ SIEM / Audit")

    st.markdown("---")

    st.markdown("## ⚙️ Stack")

    st.write("- Streamlit")
    st.write("- LangChain")
    st.write("- Ollama")
    st.write("- Mistral")

    st.markdown("---")

    st.caption("Enterprise Security Architecture Platform")