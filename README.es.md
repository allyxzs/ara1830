<p align="center"><img src="assets/demo.gif" alt="ARA 1830 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1830 logo" width="120"></p>

# ARA 1830 — Planificador de Día de Museos

**Horarios de apertura, entradas con hora y el paseo entre galerías — una ruta tranquila.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1830/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1830 programa un día de museos: dados horarios de apertura y cierre, duración de visitas, tiempo de traslado entre museos y precios de entradas, construye la línea de tiempo sala a sala, cuenta la espera antes de la apertura, marca visitas que terminarían tras el cierre y suma las entradas.

- Interfaz de plano de galería con salas tocables
- Línea de tiempo con esperas, alertas de cierre y total de entradas
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1830](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1830 demo
./bin/ara1830 plan exemplo/museums.json
./bin/ara1830 grafico assets/grafico.svg
./bin/ara1830 serve   # http://127.0.0.1:18300
make check
```

## Demo determinista

```text
ARA 1830 — Museum Day Planner (demo, 2026-12-18)
- History Museum         9:00-11:30  ticket 20
- Modern Art Gallery     11:55-13:55  ticket 18
- Science Museum         14:15-16:15  ticket 14
3 museums · tickets 52 · finish 16:15 · visit 6.5 h
```

## Entrada de ejemplo

Mira [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1830","porta":18300}` |
| GET | `/api/demo` | Resultado de la demo determinista |
| POST | `/api/plan` | Calcular desde JSON |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Los horarios, precios y reglas de entrada con hora son los valores que introduces — los museos cambian horarios en festivos, exposiciones y última entrada. Esto **no** sustituye el sitio oficial de cada museo; confirma apertura, última entrada y necesidad de reserva antes de ir.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
