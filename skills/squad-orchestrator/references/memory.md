# Memória Evolutiva do Engineering Agent Squad

Registro vivo de padrões comprovados, armadilhas evitadas e boas práticas reutilizáveis entre projetos.
*(Regra absoluta: nunca gravar senhas, tokens, IPs reais, MACs reais ou dados pessoais aqui.)*

## Padrões Comprovados
- **Hierarquia de Modelos**: usar `pro` para arquitetura/design/OWASP/revisão final, `flash` para implementação/QA/verificação em browser ou dispositivo e `flash_lite` para extração de logs, scripts e documentação maximiza qualidade mantendo velocidade e eficiência.
- **Posse Exclusiva de Arquivos**: ao rodar 5+ agentes em paralelo na Onda 2, atribuir arquivos disjuntos por agente e deixar um integrador na Onda 3 elimina conflitos de merge/sobrescrita.
- **SQLite de Alta Confiabilidade em Serviços 24/7**: sempre ativar `PRAGMA journal_mode=WAL`, `busy_timeout`, `synchronous=NORMAL`, `auto_vacuum=INCREMENTAL`, limpeza em lotes + proteção de exceção (`database or disk is full`) nos laços de coleta para nunca derrubar threads silenciosamente.
- **Frontend Seguro Zero-XSS**: construir DOM com helpers (`el()`, `textContent`) e escape completo (`& < > " ' \``), eliminando `innerHTML` com dados externos, e impor `Content-Security-Policy: script-src 'self'` no backend.
- **Sync Seguro em LAN sem Trafegar Credenciais**: usar assinatura HMAC-SHA256 com timestamp (`±120s`) + cache de nonce anti-replay e sanitização recursiva impedindo que senhas de terceiros ou tokens cruzem o protocolo de sync.
- **Hardening Localhost / LAN (OWASP)**: proteger TODAS as rotas mutáveis com header customizado (`X-Painel: 1` ou equivalente) contra CSRF via `text/plain`, validar `Host` contra DNS rebinding, falhar fechado em `_local()` quando houver `X-Forwarded-For`, validar URLs de webhooks contra SSRF (inclusive resolução DNS privada) e limitar tamanho de senha antes de PBKDF2 contra DoS de CPU.
- **GitFlow + CI Secret Gate**: manter `main` + `develop` + `feature/*`/`release/*` e um job de CI que verifica sintaxe, testes unitários e falha imediatamente caso detecte arquivos locais sensíveis, tokens ou identificadores reais commitados.
- **Meta Quest 2 Native OpenXR + Adreno 650 (90–120Hz)**: usar `NativeActivity` + `android_native_app_glue` + `org.khronos.openxr:openxr_loader_for_android` (Prefab), Single-Pass Multiview (`GL_OVR_multiview2` + `GL_OVR_multiview_multisampled_render_to_texture` + `glInvalidateFramebuffer` no depth), `GL_SRGB8_ALPHA8` com conversão explícita `srgbToLinear` nos shaders (evitando dupla gama), `discard` em regiões transparentes de VFX, reaplicação de extensões (`XR_FB_display_refresh_rate`, `XR_FB_foveation`, `XR_EXT_performance_settings`) em `XR_SESSION_STATE_READY`, e pausa automática quando `sessionState != XR_SESSION_STATE_FOCUSED`.
- **Física VR de Alta Velocidade (480Hz + Swept CCD)**: manter simulação em espaço invariante à recalibração (`TableTransform` right-handed consistente entre vetores e quaternions), sub-stepping 480Hz com interpolação `Lerp`/`Slerp` de poses e swept collision contínua tanto bola-raquete quanto bola-rede (evitando tunneling > 80 km/h).

## Lições de Game Development (genéricas, multi-engine)
- **Uma pergunta por protótipo**: protótipos de ~1 hora que respondem a UMA pergunta de design e terminam em `BRIEF.md` com `KEEP/KILL/RETUNE` evitam semanas construindo mecânicas que não divertem; o código do protótipo é descartado ao virar produção.
- **Fixed timestep + interpolação**: lógica e física em passo fixo com acumulador, teto de sub-steps por frame (anti *spiral of death*) e render interpolado pelo `alpha` eliminam bugs que só aparecem em 72 vs 120 Hz.
- **Simulação separada da apresentação**: regras e física testáveis sem GPU/áudio permitem testes headless no CI (Godot `--headless` com `quit(1)` em falha, Unity `-batchmode -runTests`, Unreal `-nullrhi`, GoogleTest) e balance por simulação bot vs bot.
- **Frame time é o SLO do jogo**: reportar sempre p95/p99 de CPU e GPU separados vs budget (13,9/11,1/8,3 ms para 72/90/120 Hz) em hardware real com build de release; média de FPS esconde hitches.
- **Thermal soak de 30+ min** em Quest/mobile revela throttling que testes curtos nunca mostram; medir no cenário mais pesado.
- **Zero alocação por frame**: pools de objetos e buffers pré-alocados; picos de GC são a causa mais comum de hitches em Unity/C#, Godot e JavaScript.
- **GPU tile-based (Adreno/Mali)**: MSAA 4x é barato, pós-processamento full-screen é caro; descartar depth com `glInvalidateFramebuffer`; `discard` pode desligar early-Z/LRZ — usar com medição.
- **VR conforto = requisito, não polimento**: nunca mover a câmera sem input do jogador, snap turn + vignette como opções, escala real em metros, recentering sem impulsos físicos (simular em espaço invariante); enjoo é defeito `Critical`.
- **Pausa no foco perdido**: em Quest (menu do sistema), desktop (alt-tab) e mobile (background), pausar gameplay E áudio — é requisito de loja e evita bugs de física com `delta` gigante na volta.
- **Licenças desde o dia 1**: manter `ASSETS_LICENSES.md` (fonte, autor, licença, atribuição, uso de IA generativa) a cada asset importado é barato; reconstituir no fim do projeto é caro e bloqueia certificação.
- **Build de entrega cedo** (jams e lojas): exportar e testar fora do editor no primeiro dia evita perder prazos por erros de exportação, áudio bloqueado no navegador ou telas pretas.
