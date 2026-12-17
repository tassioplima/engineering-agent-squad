---
name: xr-quest-performance
description: >-
  Checklist concreto de performance e certificação para Meta Quest (2, 3, 3S, Pro) com OpenXR nativo,
  Godot, Unity ou Unreal: frame budgets por refresh rate, split CPU/GPU, OVR Metrics Tool, foveated
  rendering, multiview, MSAA, budgets de draw calls/triângulos, ASTC, thermals, comandos adb para
  níveis de performance e filtragem de logcat, e itens obrigatórios de VRC da Meta Horizon Store.
---

# XR Quest Performance & VRC Checklist

Use com `xr-engineer`, `graphics-rendering-engineer`, `technical-artist`, `qa-game-performance-engineer`, `qa-xr-comfort-engineer` e `qa-game-compliance-engineer`. Valores de budget abaixo são **pontos de partida** — a verdade é a medição no dispositivo com build de release.

## 1. Hardware & Budgets de Frame
| Dispositivo | SoC / GPU | Resolução por olho (painel) | Refresh |
|---|---|---|---|
| Quest 2 | XR2 / Adreno 650 | 1832×1920 | 72 / 80 / 90 / 120 Hz |
| Quest 3 | XR2 Gen 2 / Adreno 740 | 2064×2208 | 72 / 80 / 90 / 120 Hz |
| Quest 3S | XR2 Gen 2 / Adreno 740 | 1832×1920 | 72 / 80 / 90 / 120 Hz |
| Quest Pro | XR2+ / Adreno 650 | 1800×1920 | 72 / 90 Hz |

| Refresh | Budget | Recomendação |
|---|---|---|
| 72 Hz | 13,9 ms | mínimo de loja; padrão seguro para cenas pesadas |
| 90 Hz | 11,1 ms | bom equilíbrio conforto/custo |
| 120 Hz | 8,3 ms | jogos de reflexo/esporte rápido; exige cena enxuta |

- Meça **CPU e GPU separadamente**; ambos precisam caber no budget (com ~10% de margem).
- **Budgets iniciais de conteúdo** (por frame, ambos os olhos com multiview): Quest 2 ≈ 100–200 draw calls e ≈ 500k–750k triângulos; Quest 3/3S ≈ 200–300 draw calls e ≈ 750k–1M triângulos. Reavalie com medição: shaders caros e overdraw derrubam antes dos limites de geometria.

## 2. Render (obrigatório)
- [ ] **Multiview / Single-Pass** (`GL_OVR_multiview2`; Vulkan multiview; Unity *Single Pass Instanced/Multiview*; Godot/Unreal mobile multiview ligado).
- [ ] **MSAA 4x** no swapchain (barato em GPU tile-based); sem pós-processamento full-screen pesado (bloom/SSAO/DOF) salvo medição.
- [ ] **Fixed Foveated Rendering** (`XR_FB_foveation`) em nível Medium/High para cenas pesadas; **dynamic foveation** opcional; eye-tracked foveation no Quest Pro (`XR_META_foveation_eye_tracked`). Validar que texto/HUD crítico não fica na periferia borrada.
- [ ] Depth/stencil descartados ao fim do frame (`glInvalidateFramebuffer` / `storeOp DONT_CARE`); nenhuma leitura de framebuffer no meio do frame.
- [ ] Swapchain sRGB (`GL_SRGB8_ALPHA8`) com uma única conversão de gama; texturas de cor sRGB, dados em linear.
- [ ] Texto e UI críticos em **composition layer** (quad layer) quando possível — nitidez superior ao render no eye buffer.
- [ ] **Application SpaceWarp** apenas como decisão consciente (renderiza a metade do refresh; exige motion vectors e depth corretos; artefatos em objetos rápidos — ruim para bolas/projéteis).
- [ ] Shaders aquecidos no load (sem hitch de compilação no primeiro uso).

## 3. Assets
- [ ] Texturas **ASTC** (4x4 UI/detalhe, 6x6 geral, 8x8 fundos) com mipmaps; ETC2 apenas como fallback.
- [ ] ≤ 4 influências de osso por vértice; LODs com ~50% de redução por nível.
- [ ] Partículas e UI transparente com overdraw medido; billboards grandes perto da câmera evitados.
- [ ] Áudio: SFX curtos em memória, música em streaming.

## 4. CPU, Threads & Níveis de Performance
- [ ] `XR_EXT_performance_settings`: pedir `SUSTAINED_HIGH` para CPU/GPU no gameplay e `SUSTAINED_LOW` em menus/loads; reaplicar ao entrar em `XR_SESSION_STATE_READY`.
- [ ] Física/gameplay em fixed step; render thread separada do main thread quando a engine permitir.
- [ ] Zero alocações por frame em gameplay estável (GC = hitch).

## 5. Comandos `adb` (desenvolvimento/teste — não exigem root)
```bash
adb devices                                          # dispositivo conectado e autorizado
adb logcat -s VrApi                                  # linha periódica FPS=<atual>/<alvo>, Stale, CPU/GPU level, temperatura
adb logcat -s VrApi OpenXR AndroidRuntime DEBUG      # + exceções Java e crashes nativos
adb logcat --pid=$(adb shell pidof -s <pacote>)      # apenas o processo do jogo
adb shell setprop debug.oculus.cpuLevel 4            # forçar nível de CPU para teste (0–4/5 conforme o dispositivo)
adb shell setprop debug.oculus.gpuLevel 4            # forçar nível de GPU para teste
adb shell setprop debug.oculus.refreshRate 120       # forçar refresh rate para teste
adb shell setprop debug.oculus.foveation.level 3     # forçar nível de FFR para teste (0=off … 3/4=high)
adb shell ovrgpuprofiler -m                          # métricas de GPU em tempo real (ovrgpuprofiler -e lista métricas)
adb shell dumpsys meminfo <pacote>                   # memória do processo
adb shell cat /sys/class/thermal/thermal_zone*/temp  # leitura de temperatura (quando acessível)
adb shell perfetto -o /data/misc/perfetto-traces/trace.pftrace -t 10s sched freq gfx view   # trace de sistema
adb pull /data/misc/perfetto-traces/trace.pftrace    # abrir em ui.perfetto.dev
```
- `setprop debug.*` serve para **diagnóstico**; o comportamento de produção deve vir das extensões OpenXR no código. Propriedades são resetadas no reboot.
- **OVR Metrics Tool**: overlay em tempo real + gravação CSV (FPS, stale frames, CPU/GPU level e utilização, temperatura, bateria) — use o CSV como evidência do gate.
- **RenderDoc (fork Meta)** para captura de frame e custo por draw; **Perfetto** para CPU/threads/pacing.

## 6. Thermal Soak (obrigatório antes do gate)
- [ ] 30+ min no cenário mais pesado, headset em uso real (não sobre a mesa ao sol), bateria acima de 50% no início.
- [ ] Registrar no início e no fim: FPS médio, % stale frames, níveis CPU/GPU, temperatura; **falha se o FPS cair abaixo do refresh-alvo** ou se o sistema reduzir níveis de clock de forma sustentada.

## 7. VRC — Itens Obrigatórios (confira sempre a lista oficial vigente no Meta Horizon Developer Center)
- [ ] **Performance**: mantém o frame rate do refresh declarado (mínimo 72 Hz) em gameplay normal.
- [ ] **Estabilidade**: sem crashes, travamentos ou telas pretas longas; inicia em tempo razoável com indicador de carregamento.
- [ ] **Menu do sistema / foco**: ao abrir o menu universal (botão Meta) ou perder foco, o app **pausa gameplay e áudio** e não renderiza mãos/controles próprios sobre a UI do sistema; retoma corretamente.
- [ ] **Botão Meta reservado** ao sistema; botão de menu do controle abre o menu do app.
- [ ] **Recentering** tratado sem quebrar estado; **boundary/guardian** respeitado.
- [ ] **Input**: suporta os controles exigidos para o dispositivo; se oferecer hand tracking, transições controle↔mãos sem travar.
- [ ] **Tracking perdido / headset removido**: pausa e retoma corretamente.
- [ ] **Packaging**: `arm64-v8a`, target SDK exigido, `com.oculus.intent.category.VR` (ou categoria OpenXR imersiva), `android.hardware.vr.headtracking`, `com.oculus.supportedDevices` com os dispositivos realmente testados, sem permissões desnecessárias, `versionCode` incrementado a cada upload.
- [ ] **Segurança/privacidade**: política de privacidade, Data Use Checkup coerente com dados coletados; nenhum segredo no APK.
- [ ] **Conforto**: classificação de conforto declarada coerente (ver `qa-xr-comfort-engineer`).
- [ ] **Áudio**: sem som quando o app não está em foco.

## 8. Evidências para o Game Quality Gate
CSV do OVR Metrics (sessão de gameplay + soak), recortes de `adb logcat -s VrApi`, captura RenderDoc do frame mais caro, checklist VRC preenchido com data da lista oficial consultada.
