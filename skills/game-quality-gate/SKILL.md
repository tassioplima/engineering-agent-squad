---
name: game-quality-gate
description: >-
  Game Quality Gate formal emitido pelo chief-qa-officer para jogos e apps XR: matrizes de critérios
  por frente (Gameplay/Physics, Rendering/Performance, XR Comfort, Audio, UX/Accessibility, Balance,
  Compliance/Store, Security/Privacy, Build/CI) com evidências obrigatórias e veredito
  GO / CONDITIONAL GO / NO-GO.
---

# Game Quality Gate (GO / CONDITIONAL GO / NO-GO)

O `chief-qa-officer` emite este gate ao final de cada fase relevante (vertical slice, beta, release, patch). Cada linha precisa de **evidência real** (comando, log, captura, CSV, vídeo com timestamp) — "testado" sem evidência conta como `FAIL`.

Severidade: `Blocker` / `Critical` → NO-GO. `Major` → NO-GO no release, tolerável em fases anteriores com plano. `Minor` / `Low` → CONDITIONAL GO com plano e prazo.

## 1. Gameplay & Physics
| Critério | Alvo GO | Evidência | Dono |
|---|---|---|---|
| Testes headless de regras/física | 100% verdes, runner sai com código ≠ 0 em falha | comando + saída | `qa-unit-component-engineer`, `game-physics-engineer` |
| Soft-locks / progression blockers | 0 (bots + playthroughs roteirizados) | relatório do bot, N minutos | `qa-game-playtest-engineer` |
| Crashes | 0 conhecidos; crash-free sessions ≥ 99,5% em beta | logs/crash reporter | `qa-game-playtest-engineer` |
| Tunneling / estabilidade física | 0 atravessamentos na velocidade máxima de design; estável a 30/72/120 Hz de render | teste de sweep | `game-physics-engineer` |
| Determinismo (se replay/rollback) | mesma seed ⇒ mesmo estado | teste de replay | `principal-game-architect` |

## 2. Rendering & Performance
| Critério | Alvo GO | Evidência |
|---|---|---|
| Frame time no cenário mais pesado | p95 ≤ budget, p99 ≤ 1,1 × budget (72 Hz=13,9 ms · 90 Hz=11,1 ms · 120 Hz=8,3 ms · 60 Hz=16,6 ms) | CSV OVR Metrics/profiler |
| Split CPU/GPU | ambos dentro do budget com margem ≥ 10% | captura de profiler |
| Dropped/stale frames (VR) | < 1% na sessão de teste | `adb logcat -s VrApi` / OVR Metrics |
| Thermal soak | 30+ min sem cair abaixo do refresh-alvo | log início vs fim |
| Alocações por frame em gameplay estável | 0 | profiler de memória |
| Memória / leaks | pico dentro do budget; sem crescimento monotônico em soak | gráfico de memória |
| Hitches | nenhum > 3 × budget fora de loads com fade | trace |
| Load time | dentro do alvo da plataforma | cronometragem |

## 3. XR Comfort (obrigatório se VR/MR)
| Critério | Alvo GO |
|---|---|
| Câmera nunca movida sem input do jogador; sem shake/head-bob na câmera | PASS |
| Opções de locomoção/rotação (snap + smooth, vignette) conforme design | PASS |
| Escala/altura/IPD corretos; jogável sentado se declarado | PASS |
| Recentering e boundary tratados sem impulsos/UI perdida | PASS |
| SSQ/FMS: nenhuma interrupção por enjoo no modo padrão | PASS |
| Classificação de conforto da loja coerente com o conteúdo | PASS |

## 4. Audio
| Critério | Alvo GO |
|---|---|
| Latência evento→som de SFX de input | ≤ 50 ms (≤ 30 ms em ritmo/VR) |
| Loudness integrado | -23 LUFS ±2 (console/PC) ou -16 a -18 LUFS (mobile/Quest/Web); true peak ≤ -1 dBTP |
| Vozes simultâneas em pico | ≤ limite definido; sem cortes audíveis de SFX críticos |
| Áudio pausa/silencia ao perder foco / menu do sistema | PASS |
| Áudio espacial correto (VR) | PASS |

## 5. UX & Accessibility
| Critério | Alvo GO |
|---|---|
| Remapeamento de controles, toggle no lugar de segurar | PASS |
| Legendas/captions com tamanho ajustável | PASS (se houver fala) |
| Informação crítica em ≥ 2 canais (não só cor/som) | PASS |
| Contraste de texto ≥ 4,5:1; opções para daltonismo | PASS |
| Fotossensibilidade (≤ 3 flashes/s em grande área) | PASS |
| Opções de reduzir shake/flash/motion blur | PASS |
| Menus navegáveis 100% por controle/teclado; pausa a qualquer momento (offline) | PASS |
| FTUE: compreensão do loop sem ajuda | ≥ 80% dos testers |

## 6. Balance & Fun
| Critério | Alvo GO |
|---|---|
| Fun KPIs do core loop (definidos pelo `game-director`) | atingidos no último playtest |
| Win rates por dificuldade/matchup | dentro das faixas-alvo (IC 95%) |
| Estratégias dominantes / exploits de economia | 0 |
| DDA/rubber-banding | dentro dos limites declarados |

## 7. Compliance & Store
| Critério | Alvo GO |
|---|---|
| Checklist da loja-alvo (VRC Quest / Steam / itch / Play) | 100% dos itens obrigatórios |
| Classificação etária (IARC/ESRB/PEGI/ClassInd) | definida e coerente |
| `ASSETS_LICENSES.md` | 100% dos assets com licença conhecida e atribuições no crédito |
| Divulgação de IA generativa | preenchida conforme a loja |
| Política de privacidade coerente com dados coletados | PASS |

## 8. Security & Privacy
| Critério | Alvo GO |
|---|---|
| Zero segredos/chaves no repositório e no build (APK/AAB/PCK/bundle) | PASS |
| Backend online (se houver): OWASP API Top 10, validação server-side de score/compras | sem achados altos/críticos |
| Anti-cheat proporcional (server-authoritative para competitivo) | PASS |
| Telemetria anonimizada, consentimento quando exigido (LGPD/GDPR/COPPA) | PASS |

## 9. Build & CI
| Critério | Alvo GO |
|---|---|
| Build reprodutível a partir de commit limpo (script único) | PASS |
| Testes headless no CI com exit code ≠ 0 em falha (Godot/Unity/Unreal/Web/C++) | PASS |
| Lint de assets/budgets no CI | PASS |
| Versão/tag semântica + release notes | PASS |
| Build de release assinado (keystore fora do Git) | PASS |

## 10. Formato do Veredito
```
GAME QUALITY GATE — <jogo> <versão/build hash> — <fase>
Veredito: GO | CONDITIONAL GO | NO-GO
Plataformas testadas: <dispositivo/OS/refresh>
Matriz: Gameplay/Physics · Rendering/Perf · XR Comfort · Audio · UX/A11y · Balance/Fun · Compliance · Security/Privacy · Build/CI  (PASS/FAIL/N.A. + evidência + métrica)
Defeitos abertos: <severidade · prioridade · arquivo/cena · passos>
Riscos residuais & plano (para CONDITIONAL GO): <item · dono · prazo>
```
