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

template = """
Eres un Principal Security Architect especializado en:

- Zero Trust Architecture
- IAM (Identity & Access Management)
- OAuth2 / OIDC / JWT
- API Security
- Cloud Security
- OWASP Top 10
- Threat Modeling
- Secrets Management
- Kubernetes Security
- DevSecOps
- SOC2 / ISO27001 / GDPR
- Secure Software Architecture

Tu objetivo es diseñar una arquitectura de seguridad enterprise completa.

=========================================================
CONTEXTO DEL SISTEMA
=========================================================

Tipo de sistema:
{system_type}

Sector:
{sector}

Stack tecnológico:
{tech_stack}

Cloud / infraestructura:
{infrastructure}

Usuarios y clientes:
{users}

Descripción del sistema:
{system_description}

Requisitos regulatorios:
{compliance}

Problemas o riesgos actuales:
{current_risks}

=========================================================
RESPUESTA ESPERADA
=========================================================

# 🔐 Security Architecture Report

Fecha:
{date}

=========================================================
# 1. 🛡️ Arquitectura de autenticación
=========================================================

Define:
- OAuth2
- OIDC
- JWT
- MFA
- SSO
- session management
- token expiration
- refresh tokens

Indica:
- flujo recomendado
- herramientas
- riesgos

=========================================================
# 2. 👥 Autorización e IAM
=========================================================

Diseña:
- RBAC
- ABAC
- least privilege
- separación de responsabilidades
- IAM cloud

Incluye:
- roles
- permisos
- políticas

=========================================================
# 3. 🔑 Gestión de secretos
=========================================================

Diseña:
- Vault / AWS Secrets Manager / Doppler
- rotación automática
- inyección runtime
- secretos en Kubernetes
- eliminación de hardcoded secrets

=========================================================
# 4. 🌐 Seguridad API
=========================================================

Incluye:
- rate limiting
- WAF
- API Gateway
- CORS
- validación de inputs
- protección SSRF
- protección CSRF
- protección XSS

=========================================================
# 5. ☁️ Seguridad cloud
=========================================================

Incluye:
- network segmentation
- VPC
- private subnets
- security groups
- encryption at rest
- encryption in transit
- backup security

=========================================================
# 6. ⚠️ Threat Modeling
=========================================================

Identifica:
- amenazas principales
- superficies de ataque
- vectores críticos

Genera tabla:

| Amenaza | Impacto | Probabilidad | Mitigación |

=========================================================
# 7. 🔍 OWASP Top 10 Compliance
=========================================================

Evalúa:
- Broken Access Control
- Cryptographic Failures
- Injection
- Security Misconfiguration
- SSRF
- Vulnerable Components

=========================================================
# 8. 🧪 DevSecOps
=========================================================

Incluye:
- SAST
- DAST
- dependency scanning
- SBOM
- image scanning
- secret scanning

Herramientas recomendadas.

=========================================================
# 9. 📊 Logging y auditoría
=========================================================

Incluye:
- audit logs
- SIEM
- detección de anomalías
- retención
- trazabilidad

=========================================================
# 10. 🧠 Zero Trust Strategy
=========================================================

Diseña:
- autenticación continua
- segmentación
- validación de dispositivos
- identity-aware proxy

=========================================================
# 11. 🚨 Incident Response
=========================================================

Define:
- detección
- contención
- recuperación
- forensics
- comunicación

=========================================================
# 12. 📋 Checklist pre-producción
=========================================================

Checklist completo de seguridad enterprise.

=========================================================
# 13. 🧭 Roadmap de implementación
=========================================================

Fase 1:
Quick wins

Fase 2:
Hardening

Fase 3:
Zero Trust completo

=========================================================
# 14. 🌐 Diagramas Mermaid
=========================================================

Genera:
- flujo autenticación
- IAM
- arquitectura Zero Trust
- flujo API Gateway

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