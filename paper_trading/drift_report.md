# Relatorio de drift (Etapa 7)
Gerado em 2026-12-15 16:35

> **Como ler**: INSUFICIENTE nao e um defeito, e o resultado correto enquanto nao ha amostra independente suficiente. Limiares fixados em `config.py` antes de qualquer resultado. Nenhum modelo e trocado automaticamente.

## SPY
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 70
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 51 dia(s) pos-correcao (dif. relativa max 1.17e-15, dif. de posicao max 5.55e-17)
- **Drift de features** (69 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.22 desvios, p empirico 0.244
  - momentum_20: deslocamento -0.38 desvios, p empirico 0.311
  - momentum_60: deslocamento -0.26 desvios, p empirico 0.688
  - volatility_20: deslocamento -0.26 desvios, p empirico 0.716
  - sma_distance_50: deslocamento -0.34 desvios, p empirico 0.501
- **Desempenho vs. previsor ingenuo (taxa-base 68.6%)**: **INSUFICIENTE** -- 50 dias com resultado maduro = 2.5 amostras efetivas (minimo 6); vantagem media de Brier -0.0153, IC95% [-0.0431, +0.0191]
- **Challenger** (treinado ate 2026-10-09, avaliado a partir de 2026-10-12): **INSUFICIENTE** -- 1.2 amostras efetivas, vantagem media +0.0258, IC indisponivel

## AAPL
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 70
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 51 dia(s) pos-correcao (dif. relativa max 5.77e-16, dif. de posicao max 8.33e-17)
- **Drift de features** (69 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.02 desvios, p empirico 0.943
  - momentum_20: deslocamento +0.08 desvios, p empirico 0.850
  - momentum_60: deslocamento +0.12 desvios, p empirico 0.821
  - volatility_20: deslocamento -0.72 desvios, p empirico 0.210
  - sma_distance_50: deslocamento +0.05 desvios, p empirico 0.918
- **Desempenho vs. previsor ingenuo (taxa-base 63.1%)**: **INSUFICIENTE** -- 50 dias com resultado maduro = 2.5 amostras efetivas (minimo 6); vantagem media de Brier +0.0013, IC95% [-0.0016, +0.0026]
- **Challenger** (treinado ate 2026-10-09, avaliado a partir de 2026-10-12): **INSUFICIENTE** -- 1.2 amostras efetivas, vantagem media -0.0016, IC indisponivel

## PETR4.SA
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 64
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 45 dia(s) pos-correcao (dif. relativa max 5.91e-16, dif. de posicao max 8.33e-17)
- **Drift de features** (67 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.09 desvios, p empirico 0.701
  - momentum_20: deslocamento -0.06 desvios, p empirico 0.908
  - momentum_60: deslocamento +0.49 desvios, p empirico 0.447
  - volatility_20: deslocamento -0.04 desvios, p empirico 0.964
  - sma_distance_50: deslocamento +0.10 desvios, p empirico 0.855
- **Desempenho vs. previsor ingenuo (taxa-base 59.7%)**: **INSUFICIENTE** -- 48 dias com resultado maduro = 2.4 amostras efetivas (minimo 6); vantagem media de Brier +0.0121, IC95% [-0.0097, +0.0467]
- **Challenger** (treinado ate 2026-10-08, avaliado a partir de 2026-10-09): **INSUFICIENTE** -- 1.2 amostras efetivas, vantagem media -0.0254, IC indisponivel

## VALE3.SA
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 64
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 45 dia(s) pos-correcao (dif. relativa max 7.49e-16, dif. de posicao max 9.71e-17)
- **Drift de features** (67 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.47 desvios, p empirico 0.069
  - momentum_20: deslocamento -0.79 desvios, p empirico 0.114
  - momentum_60: deslocamento -0.91 desvios, p empirico 0.208
  - volatility_20: deslocamento -0.32 desvios, p empirico 0.692
  - sma_distance_50: deslocamento -0.93 desvios, p empirico 0.141
- **Desempenho vs. previsor ingenuo (taxa-base 56.5%)**: **INSUFICIENTE** -- 48 dias com resultado maduro = 2.4 amostras efetivas (minimo 6); vantagem media de Brier +0.0216, IC95% [+0.0216, +0.0216]
- **Challenger** (treinado ate 2026-10-08, avaliado a partir de 2026-10-09): **INSUFICIENTE** -- 1.2 amostras efetivas, vantagem media -0.0160, IC indisponivel
