# Relatorio de drift (Etapa 7)
Gerado em 2026-12-08 08:05

> **Como ler**: INSUFICIENTE nao e um defeito, e o resultado correto enquanto nao ha amostra independente suficiente. Limiares fixados em `config.py` antes de qualquer resultado. Nenhum modelo e trocado automaticamente.

## SPY
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 65
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 46 dia(s) pos-correcao (dif. relativa max 1.17e-15, dif. de posicao max 5.55e-17)
- **Drift de features** (64 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.12 desvios, p empirico 0.510
  - momentum_20: deslocamento -0.29 desvios, p empirico 0.438
  - momentum_60: deslocamento -0.21 desvios, p empirico 0.738
  - volatility_20: deslocamento -0.38 desvios, p empirico 0.551
  - sma_distance_50: deslocamento -0.27 desvios, p empirico 0.596
- **Desempenho vs. previsor ingenuo (taxa-base 68.6%)**: **INSUFICIENTE** -- 45 dias com resultado maduro = 2.2 amostras efetivas (minimo 6); vantagem media de Brier -0.0024, IC95% [-0.0329, +0.0237]
- **Challenger** (treinado ate 2026-10-07, avaliado a partir de 2026-10-08): **INSUFICIENTE** -- 1.1 amostras efetivas, vantagem media +0.0107, IC indisponivel

## AAPL
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 65
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 46 dia(s) pos-correcao (dif. relativa max 5.75e-16, dif. de posicao max 8.33e-17)
- **Drift de features** (64 dias ao vivo): sem alerta
  - momentum_5: deslocamento +0.02 desvios, p empirico 0.927
  - momentum_20: deslocamento +0.13 desvios, p empirico 0.772
  - momentum_60: deslocamento +0.15 desvios, p empirico 0.800
  - volatility_20: deslocamento -0.73 desvios, p empirico 0.208
  - sma_distance_50: deslocamento +0.09 desvios, p empirico 0.875
- **Desempenho vs. previsor ingenuo (taxa-base 63.1%)**: **INSUFICIENTE** -- 45 dias com resultado maduro = 2.2 amostras efetivas (minimo 6); vantagem media de Brier +0.0007, IC95% [-0.0019, +0.0017]
- **Challenger** (treinado ate 2026-10-07, avaliado a partir de 2026-10-08): **INSUFICIENTE** -- 1.1 amostras efetivas, vantagem media -0.0018, IC indisponivel

## PETR4.SA
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 59
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 40 dia(s) pos-correcao (dif. relativa max 4.25e-16, dif. de posicao max 8.33e-17)
- **Drift de features** (61 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.08 desvios, p empirico 0.747
  - momentum_20: deslocamento -0.00 desvios, p empirico 0.999
  - momentum_60: deslocamento +0.62 desvios, p empirico 0.360
  - volatility_20: deslocamento -0.01 desvios, p empirico 0.994
  - sma_distance_50: deslocamento +0.25 desvios, p empirico 0.630
- **Desempenho vs. previsor ingenuo (taxa-base 59.7%)**: **INSUFICIENTE** -- 42 dias com resultado maduro = 2.1 amostras efetivas (minimo 6); vantagem media de Brier +0.0160, IC95% [-0.0138, +0.0484]
- **Challenger** (treinado ate 2026-10-05, avaliado a partir de 2026-10-06): **INSUFICIENTE** -- 1.1 amostras efetivas, vantagem media -0.0032, IC indisponivel

## VALE3.SA
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 59
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 40 dia(s) pos-correcao (dif. relativa max 7.49e-16, dif. de posicao max 9.71e-17)
- **Drift de features** (61 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.49 desvios, p empirico 0.070
  - momentum_20: deslocamento -0.76 desvios, p empirico 0.131
  - momentum_60: deslocamento -0.85 desvios, p empirico 0.256
  - volatility_20: deslocamento -0.33 desvios, p empirico 0.671
  - sma_distance_50: deslocamento -0.93 desvios, p empirico 0.149
- **Desempenho vs. previsor ingenuo (taxa-base 56.5%)**: **INSUFICIENTE** -- 42 dias com resultado maduro = 2.1 amostras efetivas (minimo 6); vantagem media de Brier +0.0216, IC95% [+0.0216, +0.0216]
- **Challenger** (treinado ate 2026-10-05, avaliado a partir de 2026-10-06): **INSUFICIENTE** -- 1.1 amostras efetivas, vantagem media -0.0171, IC indisponivel
