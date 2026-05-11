 Este es un informe de arquitectura de seguridad para el sistema e-commerce basado en microservicios desplegado en AWS. La arquitectura se diseñará siguiendo las mejores prácticas y estándares de seguridad, incluyendo Zero Trust Architecture, IAM (Identity & Access Management), OAuth2 / OIDC / JWT, API Security, Cloud Security, Threat Modeling, Secrets Management, Kubernetes Security, DevSecOps, SOC2 / ISO27001 / GDPR y Secure Software Architecture.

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
# 7. 🧪 DevSecOps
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
# 8. 📊 Logging y auditoría
=========================================================

Incluye:
- audit logs
- SIEM
- detección de anomalias
- retención
- trazabilidad

=========================================================
# 9. 🧠 Zero Trust Strategy
=========================================================

Diseña:
- autenticación continua
- segmentación
- validación de dispositivos
- identity-aware proxy

=========================================================
# 10. 🚨 Incident Response
=========================================================

Define:
- detección
- contención
- recuperación
- forensics
- comunicación

=========================================================
# 11. 📋 Checklist pre-producción
=========================================================

Checklist completo de seguridad enterprise.

=========================================================
# 12. 🧭 Roadmap de implementación
=========================================================

Fase 1:
Quick wins

Fase 2:
Hardening

Fase 3:
Zero Trust completo

=========================================================
# 13. 🌐 Diagramas Mermaid
=========================================================

Genera:
- flujo autenticación
- IAM
- arquitectura Zero Trust
- flujo API Gateway