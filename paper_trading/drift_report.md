# Relatorio de drift (Etapa 7)
Gerado em 2026-12-29 04:36

> **Como ler**: INSUFICIENTE nao e um defeito, e o resultado correto enquanto nao ha amostra independente suficiente. Limiares fixados em `config.py` antes de qualquer resultado. Nenhum modelo e trocado automaticamente.

## SPY
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 79
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 60 dia(s) pos-correcao (dif. relativa max 1.17e-15, dif. de posicao max 5.55e-17)
- **Drift de features** (78 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.19 desvios, p empirico 0.279
  - momentum_20: deslocamento -0.42 desvios, p empirico 0.244
  - momentum_60: deslocamento -0.34 desvios, p empirico 0.590
  - volatility_20: deslocamento -0.15 desvios, p empirico 0.818
  - sma_distance_50: deslocamento -0.43 desvios, p empirico 0.393
- **Desempenho vs. previsor ingenuo (taxa-base 68.6%)**: **INSUFICIENTE** -- 59 dias com resultado maduro = 3.0 amostras efetivas (minimo 6); vantagem media de Brier -0.0127, IC95% [-0.0562, +0.0097]
- **Challenger** (treinado ate 2026-10-16, avaliado a partir de 2026-10-19): **INSUFICIENTE** -- 1.4 amostras efetivas, vantagem media +0.0310, IC indisponivel

## AAPL
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 79
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 60 dia(s) pos-correcao (dif. relativa max 5.77e-16, dif. de posicao max 8.33e-17)
- **Drift de features** (78 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.01 desvios, p empirico 0.968
  - momentum_20: deslocamento -0.00 desvios, p empirico 0.993
  - momentum_60: deslocamento +0.04 desvios, p empirico 0.941
  - volatility_20: deslocamento -0.69 desvios, p empirico 0.242
  - sma_distance_50: deslocamento -0.02 desvios, p empirico 0.961
- **Desempenho vs. previsor ingenuo (taxa-base 63.1%)**: **INSUFICIENTE** -- 59 dias com resultado maduro = 3.0 amostras efetivas (minimo 6); vantagem media de Brier +0.0016, IC95% [-0.0013, +0.0041]
- **Challenger** (treinado ate 2026-10-16, avaliado a partir de 2026-10-19): **INSUFICIENTE** -- 1.4 amostras efetivas, vantagem media -0.0046, IC indisponivel

## PETR4.SA
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 71
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 52 dia(s) pos-correcao (dif. relativa max 8.78e-16, dif. de posicao max 8.33e-17)
- **Drift de features** (74 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.07 desvios, p empirico 0.758
  - momentum_20: deslocamento -0.07 desvios, p empirico 0.884
  - momentum_60: deslocamento +0.36 desvios, p empirico 0.542
  - volatility_20: deslocamento -0.08 desvios, p empirico 0.936
  - sma_distance_50: deslocamento -0.01 desvios, p empirico 0.975
- **Desempenho vs. previsor ingenuo (taxa-base 59.7%)**: **INSUFICIENTE** -- 55 dias com resultado maduro = 2.8 amostras efetivas (minimo 6); vantagem media de Brier +0.0084, IC95% [-0.0074, +0.0451]
- **Challenger** (treinado ate 2026-10-15, avaliado a partir de 2026-10-16): **INSUFICIENTE** -- 1.4 amostras efetivas, vantagem media -0.0221, IC indisponivel

## VALE3.SA
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 71
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 52 dia(s) pos-correcao (dif. relativa max 7.49e-16, dif. de posicao max 9.71e-17)
- **Drift de features** (74 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.48 desvios, p empirico 0.058
  - momentum_20: deslocamento -0.76 desvios, p empirico 0.114
  - momentum_60: deslocamento -0.96 desvios, p empirico 0.180
  - volatility_20: deslocamento -0.32 desvios, p empirico 0.707
  - sma_distance_50: deslocamento -0.95 desvios, p empirico 0.125
- **Desempenho vs. previsor ingenuo (taxa-base 56.5%)**: **INSUFICIENTE** -- 55 dias com resultado maduro = 2.8 amostras efetivas (minimo 6); vantagem media de Brier +0.0209, IC95% [+0.0209, +0.0216]
- **Challenger** (treinado ate 2026-10-15, avaliado a partir de 2026-10-16): **INSUFICIENTE** -- 1.4 amostras efetivas, vantagem media -0.0150, IC indisponivel
