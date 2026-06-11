# 🍅 Focus Timer

Un temporizador Pomodoro minimalista para la terminal, escrito en Python.

## Características

- Sesiones de enfoque (25 min), descanso corto (5 min) y descanso largo (15 min)
- Barra de progreso visual en la terminal
- Sonido de notificación al terminar cada sesión
- Estadísticas de sesiones del día y totales
- Historial guardado en `sessions.json`

## Uso

```bash
python3 timer.py
```

Luego elige una opción del menú:

| Opción | Modo              | Duración |
|--------|-------------------|----------|
| `1`    | Sesión de enfoque | 25 min   |
| `2`    | Descanso corto    | 5 min    |
| `3`    | Descanso largo    | 15 min   |
| `q`    | Salir             | —        |

## Requisitos

- Python 3.6+
- macOS (para el sonido de notificación) — en otros sistemas usa el bell del terminal

## Archivos

- `timer.py` — código principal
- `sessions.json` — historial de sesiones (se crea automáticamente)
