<p align="center"><img src="assets/demo.gif" alt="ARA 1830 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1830 logo" width="120"></p>

# ARA 1830 — Planejador de Dia de Museus

**Horários de abertura, ingressos com hora marcada e a caminhada entre galerias — uma rota tranquila.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1830/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1830 monta um dia de museus: dados horários de abertura e fechamento, duração das visitas, tempo de deslocamento entre museus e preços de ingressos, constrói a linha do tempo sala a sala, conta a espera antes da abertura, sinaliza visitas que terminariam após o fechamento e soma os ingressos.

- Interface de planta de galeria com salas tocáveis
- Linha do tempo com esperas, alertas de fechamento e total de ingressos
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1830](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python 3, só biblioteca padrão)

```bash
./bin/ara1830 demo
./bin/ara1830 plan exemplo/museums.json
./bin/ara1830 grafico assets/grafico.svg
./bin/ara1830 serve   # http://127.0.0.1:18300
make check
```

## Demo determinística

```text
ARA 1830 — Museum Day Planner (demo, 2026-12-18)
- History Museum         9:00-11:30  ticket 20
- Modern Art Gallery     11:55-13:55  ticket 18
- Science Museum         14:15-16:15  ticket 14
3 museums · tickets 52 · finish 16:15 · visit 6.5 h
```

## Entrada de exemplo

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1830","porta":18300}` |
| GET | `/api/demo` | Resultado da demo determinística |
| POST | `/api/plan` | Calcular a partir de JSON |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Horários, preços e regras de ingresso com hora são os valores que você digita — museus mudam horários em feriados, exposições e última entrada. Isto **não** substitui o site oficial de cada museu; confirme abertura, última entrada e necessidade de reserva antes de ir.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
