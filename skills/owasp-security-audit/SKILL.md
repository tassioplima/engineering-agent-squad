---
name: owasp-security-audit
description: >-
  Checklist operacional de auditoria e hardening baseado em OWASP Top 10, OWASP ASVS
  e OWASP API Security Top 10, mais gate automático de varredura de segredos no Git.
---

# OWASP Security Audit & Secret Gate

1. Delegue a auditoria principal para `owasp-security-specialist` (`Model: "pro"`).
2. Verifique obrigatoriamente os 10 pilares OWASP:
   - A01 Access Control (CSRF em TODOS os POST/PUT/DELETE, DNS Rebinding, proxy headers fail-closed)
   - A02 Crypto (PBKDF2/Argon2 com limite de tamanho de entrada, HMAC `compare_digest`, `0600`/`UMask=0077`)
   - A03 Injection (SQL parametrizado, zero `innerHTML` inseguro, sem `shell=True`)
   - A04 Insecure Design (anti-replay timestamp + nonce, rate limiting, limites de payload)
   - A05 Misconfiguration (CSP estrita sem `unsafe-inline` em scripts, XFO DENY, nosniff, Referrer-Policy)
   - A06 Outdated Components
   - A07 Auth Failures (rotação de segredo de sessão ao trocar senha, logout)
   - A08 Integrity Failures (CI com gate de segredos)
   - A09 Logging Failures (sanitizar URLs secretas, tokens e credenciais nos logs)
   - A10 SSRF (bloquear loopback/RFC1918/link-local na URL e após resolução DNS)
3. Antes de todo commit/push, execute varredura de segredos em `git diff --cached` e arquivos rastreados.
