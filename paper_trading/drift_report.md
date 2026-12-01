# Relatorio de drift (Etapa 7)
Gerado em 2026-12-01 11:38

> **Como ler**: INSUFICIENTE nao e um defeito, e o resultado correto enquanto nao ha amostra independente suficiente. Limiares fixados em `config.py` antes de qualquer resultado. Nenhum modelo e trocado automaticamente.

## SPY
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 60
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 41 dia(s) pos-correcao (dif. relativa max 1.17e-15, dif. de posicao max 5.55e-17)
- **Drift de features** (59 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.17 desvios, p empirico 0.384
  - momentum_20: deslocamento -0.30 desvios, p empirico 0.444
  - momentum_60: deslocamento -0.19 desvios, p empirico 0.764
  - volatility_20: deslocamento -0.52 desvios, p empirico 0.367
  - sma_distance_50: deslocamento -0.26 desvios, p empirico 0.612
- **Desempenho vs. previsor ingenuo (taxa-base 68.6%)**: **INSUFICIENTE** -- 40 dias com resultado maduro = 2.0 amostras efetivas (minimo 6); vantagem media de Brier -0.0017, IC95% [-0.0341, +0.0279]
- **Challenger** (treinado ate 2026-10-02, avaliado a partir de 2026-10-05): **INSUFICIENTE** -- 1.0 amostras efetivas, vantagem media +0.0169, IC indisponivel

## AAPL
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 60
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 41 dia(s) pos-correcao (dif. relativa max 5.75e-16, dif. de posicao max 8.33e-17)
- **Drift de features** (59 dias ao vivo): sem alerta
  - momentum_5: deslocamento +0.07 desvios, p empirico 0.801
  - momentum_20: deslocamento +0.14 desvios, p empirico 0.775
  - momentum_60: deslocamento +0.17 desvios, p empirico 0.793
  - volatility_20: deslocamento -0.74 desvios, p empirico 0.212
  - sma_distance_50: deslocamento +0.12 desvios, p empirico 0.844
- **Desempenho vs. previsor ingenuo (taxa-base 63.1%)**: **INSUFICIENTE** -- 40 dias com resultado maduro = 2.0 amostras efetivas (minimo 6); vantagem media de Brier +0.0002, IC95% [-0.0018, +0.0005]
- **Challenger** (treinado ate 2026-10-02, avaliado a partir de 2026-10-05): **INSUFICIENTE** -- 1.0 amostras efetivas, vantagem media -0.0006, IC indisponivel

## PETR4.SA
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 55
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 36 dia(s) pos-correcao (dif. relativa max 4.25e-16, dif. de posicao max 8.33e-17)
- **Drift de features** (57 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.09 desvios, p empirico 0.694
  - momentum_20: deslocamento +0.08 desvios, p empirico 0.868
  - momentum_60: deslocamento +0.70 desvios, p empirico 0.324
  - volatility_20: deslocamento +0.00 desvios, p empirico 0.998
  - sma_distance_50: deslocamento +0.36 desvios, p empirico 0.497
- **Desempenho vs. previsor ingenuo (taxa-base 59.7%)**: **INSUFICIENTE** -- 38 dias com resultado maduro = 1.9 amostras efetivas (minimo 6); vantagem media de Brier +0.0164, IC indisponivel
- **Challenger** (treinado ate 2026-10-01, avaliado a partir de 2026-10-02): **INSUFICIENTE** -- 0.9 amostras efetivas, vantagem media +0.0022, IC indisponivel

## VALE3.SA
- Modelo vigente: v1 (treinado ate 2026-08-31, 1 versao(oes) no total)
- Dias de paper trading: 55
- **Consistencia backtest-vs-real** (detecta BUG, nao drift): OK em 36 dia(s) pos-correcao (dif. relativa max 7.49e-16, dif. de posicao max 9.71e-17)
- **Drift de features** (57 dias ao vivo): sem alerta
  - momentum_5: deslocamento -0.55 desvios, p empirico 0.052
  - momentum_20: deslocamento -0.78 desvios, p empirico 0.130
  - momentum_60: deslocamento -0.80 desvios, p empirico 0.287
  - volatility_20: deslocamento -0.36 desvios, p empirico 0.642
  - sma_distance_50: deslocamento -0.92 desvios, p empirico 0.160
- **Desempenho vs. previsor ingenuo (taxa-base 56.5%)**: **INSUFICIENTE** -- 38 dias com resultado maduro = 1.9 amostras efetivas (minimo 6); vantagem media de Brier +0.0216, IC indisponivel
- **Challenger** (treinado ate 2026-10-01, avaliado a partir de 2026-10-02): **INSUFICIENTE** -- 0.9 amostras efetivas, vantagem media -0.0171, IC indisponivel
