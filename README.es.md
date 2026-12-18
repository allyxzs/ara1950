# ara1950 · Churrasco Gathering Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Cortes, acompañamientos, carbón y tiempos del fuego — planificado antes de la primera llama.**

## Qué hace

Planifica un churrasco brasileño a partir de invitados, niños, vegetarianos, apetito, duración y hora de inicio: kilos por corte (picanha, fraldinha, linguiça, frango, costela), minutos de parrilla y reposo, temperaturas internas seguras, acompañamientos, bebidas, carbón y una línea del fuego anclada a la llegada de los invitados.

## Demo (determinista, sin conexión)

```bash
./bin/ara1950 demo
./bin/ara1950 plan exemplo/churrasco.json
```

```json
{
  "guests": 12,
  "kids": 2,
  "vegetarians": 1,
  "appetite": "regular",
  "hours": 4.0,
  "start": "12:00",
  "meat_per_person_kg": 0.473,
  "total_meat_kg": 4.73,
  "cuts": [
    {
      "cut": "picanha",
      "kg": 1.42,
      "share_pct": 30,
      "grill_min": 18,
      "safe_temp_c": 63,
      "rest_min": 10
    },
    {
      "cut": "fraldinha",
      "kg": 0.95,
      "share_pct": 20,
      "grill_min": 14,
      "safe_temp_c": 63,
      "rest_min": 8
    },
    {
      "cut": "linguica",
      "kg": 0.95,
      "share_pct": 20,
      "grill_min": 16,
      "safe_temp_c": 71,
      "rest_min": 3
    },
    {
      "cut": "frango",
      "kg": 0.71,
      "share_pct": 15,
      "grill_min": 25,
      "safe_temp_c": 74,
      "rest_min": 5
    },
    {
      "cut": "costela",
      "kg": 0.71,
      "share_pct": 15,
      "grill_min": 150,
      "safe_temp_c": 88,
      "rest_min": 15
    }
  ],
  "charcoal_kg": 6.6,
  "sides": {
    "farofa_kg": 0.6,
    "vinagrete_kg": 0.96,
    "pao_de_alho_units": 24,
    "salad_kg": 0.84,
    "veggie_skewers": 3,
    "coarse_salt_g": 57
  },
  "drinks": {
    "soda_l": 6.0,
    "water_l": 4.8,
    "beer_cans_350ml": 25,
    "ice_kg": 6.0
  },
  "timeline": [
    {
      "time": "09:00",
      "step": "season_costela"
    },
    {
      "time": "09:30",
      "step": "costela_on"
    },
    {
      "time": "11:15",
      "step": "light_fire"
    },
    {
      "time": "11:40",
      "step": "linguica_frango_on"
    },
    {
      "time": "12:00",
      "step": "guests_arrive"
    },
    {
      "time": "12:15",
      "step": "picanha_fraldinha_on"
    },
    {
      "time": "12:45",
      "step": "first_round"
    },
    {
      "time": "15:30",
      "step": "last_round"
    }
  ],
  "safety_warnings": [
    "use_thermometer",
    "keep_raw_separate",
    "two_hour_rule",
    "veggie_grill_zone"
  ]
}
```

![Captura de la interfaz](assets/print.png)

Gráfico generado por la propia herramienta (`./bin/ara1950 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1950 serve        # http://127.0.0.1:19500
./bin/ara1950 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1950","porta":19500}` |
| `GET /api/demo` | resultado determinista de la demo |
| `POST /api/plan` | cálculo principal, cuerpo JSON como `exemplo/churrasco.json` |

Todos los endpoints son JSON local; nada sale de tu máquina.

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos centrales, la validación, el determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres README.

## Privacidad

Local-first: escucha solo en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Las cantidades son estimaciones de planificación: el apetito, el rendimiento del corte y las pérdidas en la parrilla varían, compra con un pequeño margen. Las temperaturas son orientación común de seguridad alimentaria, no sustituyen un termómetro de cocina ni la orientación oficial: el pollo debe llegar a 74 °C, la salchicha a 71 °C, y la comida cocida no debe quedar fuera más de 2 horas (1 hora por encima de 32 °C). Las estimaciones de alcohol son solo para planificar; bebe con responsabilidad y nunca conduzcas después de beber.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (19xx — Comida, Sabor y Orígenes).
