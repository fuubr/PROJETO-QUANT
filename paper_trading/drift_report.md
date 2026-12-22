# Relatorio de drift (Etapa 7)
Gerado em 2026-12-22 03:44

> **Como ler**: INSUFICIENTE nao e um defeito, e o resultado correto enquanto nao ha amostra independente suficiente. Limiares fixados em `config.py` antes de qualquer resultado. Nenhum modelo e trocado automaticamente.

## SPY
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 75
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 56 dia(s) pos-correcao (dif. relativa max 1.17e-15, dif. de posicao max 5.55e-17)
- **Drift de features** (74 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.25 desvios, p empirico 0.187
  - momentum_20: deslocamento -0.42 desvios, p empirico 0.260
  - momentum_60: deslocamento -0.32 desvios, p empirico 0.623
  - volatility_20: deslocamento -0.16 desvios, p empirico 0.806
  - sma_distance_50: deslocamento -0.41 desvios, p empirico 0.427
- **Desempenho vs. previsor ingenuo (taxa-base 68.6%)**: **INSUFICIENTE** -- 55 dias com resultado maduro = 2.8 amostras efetivas (minimo 6); vantagem media de Brier -0.0244, IC95% [-0.0538, +0.0137]
- **Challenger** (treinado ate 2026-10-14, avaliado a partir de 2026-10-15): **INSUFICIENTE** -- 1.4 amostras efetivas, vantagem media +0.0277, IC indisponivel

## AAPL
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 75
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 56 dia(s) pos-correcao (dif. relativa max 5.77e-16, dif. de posicao max 8.33e-17)
- **Drift de features** (74 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.06 desvios, p empirico 0.787
  - momentum_20: deslocamento +0.02 desvios, p empirico 0.949
  - momentum_60: deslocamento +0.07 desvios, p empirico 0.902
  - volatility_20: deslocamento -0.70 desvios, p empirico 0.237
  - sma_distance_50: deslocamento -0.01 desvios, p empirico 0.990
- **Desempenho vs. previsor ingenuo (taxa-base 63.1%)**: **INSUFICIENTE** -- 55 dias com resultado maduro = 2.8 amostras efetivas (minimo 6); vantagem media de Brier +0.0013, IC95% [-0.0014, +0.0035]
- **Challenger** (treinado ate 2026-10-14, avaliado a partir de 2026-10-15): **INSUFICIENTE** -- 1.4 amostras efetivas, vantagem media -0.0031, IC indisponivel

## PETR4.SA
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 69
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 50 dia(s) pos-correcao (dif. relativa max 5.91e-16, dif. de posicao max 8.33e-17)
- **Drift de features** (72 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.10 desvios, p empirico 0.642
  - momentum_20: deslocamento -0.08 desvios, p empirico 0.853
  - momentum_60: deslocamento +0.39 desvios, p empirico 0.520
  - volatility_20: deslocamento -0.07 desvios, p empirico 0.945
  - sma_distance_50: deslocamento +0.01 desvios, p empirico 0.990
- **Desempenho vs. previsor ingenuo (taxa-base 59.7%)**: **INSUFICIENTE** -- 53 dias com resultado maduro = 2.6 amostras efetivas (minimo 6); vantagem media de Brier +0.0080, IC95% [-0.0070, +0.0461]
- **Challenger** (treinado ate 2026-10-14, avaliado a partir de 2026-10-15): **INSUFICIENTE** -- 1.3 amostras efetivas, vantagem media -0.0278, IC indisponivel

## VALE3.SA
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 69
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 50 dia(s) pos-correcao (dif. relativa max 7.49e-16, dif. de posicao max 9.71e-17)
- **Drift de features** (72 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.49 desvios, p empirico 0.052
  - momentum_20: deslocamento -0.78 desvios, p empirico 0.110
  - momentum_60: deslocamento -0.95 desvios, p empirico 0.185
  - volatility_20: deslocamento -0.31 desvios, p empirico 0.717
  - sma_distance_50: deslocamento -0.95 desvios, p empirico 0.129
- **Desempenho vs. previsor ingenuo (taxa-base 56.5%)**: **INSUFICIENTE** -- 53 dias com resultado maduro = 2.6 amostras efetivas (minimo 6); vantagem media de Brier +0.0216, IC95% [+0.0216, +0.0216]
- **Challenger** (treinado ate 2026-10-14, avaliado a partir de 2026-10-15): **INSUFICIENTE** -- 1.3 amostras efetivas, vantagem media -0.0160, IC indisponivel
