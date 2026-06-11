#!/usr/bin/env python3
import time
import sys
import os
import json
import datetime
import subprocess
from pathlib import Path

# ANSI colors
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
BOLD   = "\033[1m"
DIM    = "\033[2m"
RESET  = "\033[0m"

LOG_FILE = Path(__file__).parent / "sessions.json"

MODES = {
    "work":       ("🍅 Enfoque", 25 * 60, GREEN),
    "short":      ("☕ Descanso corto", 5 * 60, CYAN),
    "long":       ("🛋  Descanso largo", 15 * 60, YELLOW),
}

BAR_WIDTH = 30


def load_log():
    if LOG_FILE.exists():
        with open(LOG_FILE) as f:
            return json.load(f)
    return []


def save_session(mode, minutes):
    log = load_log()
    log.append({
        "date": datetime.datetime.now().isoformat(timespec="seconds"),
        "type": mode,
        "minutes": minutes,
    })
    with open(LOG_FILE, "w") as f:
        json.dump(log, f, indent=2)


def show_stats():
    log = load_log()
    if not log:
        print(f"{DIM}Sin sesiones registradas aún.{RESET}")
        return

    today = datetime.date.today().isoformat()
    today_sessions = [s for s in log if s["date"].startswith(today)]
    work_today = sum(s["minutes"] for s in today_sessions if s["type"] == "work")
    total_work = sum(s["minutes"] for s in log if s["type"] == "work")

    print(f"\n{BOLD}📊 Estadísticas{RESET}")
    print(f"  Hoy:   {GREEN}{work_today} min de enfoque{RESET}  ({len([s for s in today_sessions if s['type']=='work'])} sesiones)")
    print(f"  Total: {GREEN}{total_work} min de enfoque{RESET}  ({len([s for s in log if s['type']=='work'])} sesiones)\n")


def beep():
    # Try system sound, fallback to terminal bell
    try:
        if sys.platform == "darwin":
            subprocess.run(["afplay", "/System/Library/Sounds/Glass.aiff"], check=False, capture_output=True)
        else:
            print("\a", end="", flush=True)
    except Exception:
        print("\a", end="", flush=True)


def progress_bar(elapsed, total, color):
    filled = int(BAR_WIDTH * elapsed / total)
    bar = "█" * filled + "░" * (BAR_WIDTH - filled)
    return f"{color}{bar}{RESET}"


def run_timer(mode_key):
    label, duration, color = MODES[mode_key]
    minutes, seconds = divmod(duration, 60)

    print(f"\n{BOLD}{color}{label}{RESET}  —  {minutes:02d}:{seconds:02d}\n")
    print(f"  {DIM}Ctrl+C para cancelar{RESET}\n")

    start = time.time()
    try:
        while True:
            elapsed = time.time() - start
            if elapsed >= duration:
                break
            remaining = duration - elapsed
            m, s = divmod(int(remaining), 60)
            bar = progress_bar(elapsed, duration, color)
            line = f"  {bar}  {color}{BOLD}{m:02d}:{s:02d}{RESET}"
            print(f"\r{line}   ", end="", flush=True)
            time.sleep(0.5)
    except KeyboardInterrupt:
        print(f"\n\n  {RED}Sesión cancelada.{RESET}\n")
        return False

    elapsed_min = round(duration / 60)
    save_session(mode_key, elapsed_min)
    print(f"\r  {progress_bar(duration, duration, color)}  {color}{BOLD}00:00{RESET}   ")
    beep()
    print(f"\n  {BOLD}{color}✓ ¡Listo!{RESET}  {label} completado.\n")
    return True


def menu():
    os.system("clear")
    print(f"\n{BOLD}{'─'*38}{RESET}")
    print(f"  {BOLD}🍅  Focus Timer{RESET}")
    print(f"{'─'*38}{RESET}")
    show_stats()
    print(f"  {BOLD}1.{RESET}  Sesión de enfoque    {GREEN}25 min{RESET}")
    print(f"  {BOLD}2.{RESET}  Descanso corto       {CYAN}5 min{RESET}")
    print(f"  {BOLD}3.{RESET}  Descanso largo       {YELLOW}15 min{RESET}")
    print(f"  {BOLD}q.{RESET}  Salir")
    print(f"\n{'─'*38}{RESET}")

    choice = input(f"\n  Elige una opción: ").strip().lower()
    return choice


def main():
    MAP = {"1": "work", "2": "short", "3": "long"}
    while True:
        choice = menu()
        if choice == "q":
            print(f"\n  {DIM}¡Hasta luego! 👋{RESET}\n")
            break
        elif choice in MAP:
            run_timer(MAP[choice])
            input(f"  {DIM}Presiona Enter para continuar...{RESET}")
        else:
            print(f"\n  {RED}Opción no válida. Intenta de nuevo.{RESET}")
            time.sleep(1)


if __name__ == "__main__":
    main()
