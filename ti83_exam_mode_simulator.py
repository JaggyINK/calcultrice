"""
Simulateur LED Mode Examen - TI-83 Premium CE Edition Python
=============================================================
Simule le clignotement de la LED orange du mode examen
exactement comme sur la vraie calculatrice.

La LED clignote en orange avec un cycle :
  - 0.5s allumee / 0.5s eteinte (clignotement rapide au demarrage)
  - puis 1s allumee / 3s eteinte (clignotement lent en regime)
"""

import time
import os
import sys
import datetime
import threading


# --- Couleurs ANSI ---
RESET = "\033[0m"
GRAS = "\033[1m"
DIM = "\033[2m"
BLANC = "\033[37m"
NOIR = "\033[30m"
VERT = "\033[32m"
JAUNE = "\033[33m"
CYAN = "\033[36m"
ROUGE = "\033[31m"
ORANGE = "\033[38;5;208m"
FOND_NOIR = "\033[40m"
FOND_ORANGE = "\033[48;5;208m"
FOND_JAUNE = "\033[48;5;220m"
FOND_GRIS = "\033[48;5;236m"
FOND_GRIS_CLAIR = "\033[48;5;240m"
FOND_VERT = "\033[48;5;34m"
FOND_ROUGE = "\033[48;5;160m"


def effacer():
    os.system("cls" if os.name == "nt" else "clear")


def dessiner_calculatrice(led_allumee, duree_str, phase="examen"):
    """Dessine la calculatrice TI-83 Premium CE en ASCII avec la LED."""

    # LED : cercle orange allume ou eteint
    if phase == "examen":
        if led_allumee:
            led = f"{FOND_ORANGE}{NOIR} ● LED ● {RESET}"
            led_label = f"{ORANGE}{GRAS}■ ORANGE{RESET}"
        else:
            led = f"{FOND_GRIS}{DIM} ○ LED ○ {RESET}"
            led_label = f"{DIM}○ eteinte{RESET}"
    elif phase == "desactivation":
        led = f"{FOND_VERT}{NOIR} ● LED ● {RESET}"
        led_label = f"{VERT}{GRAS}■ VERT{RESET}"
    else:
        led = f"{FOND_GRIS}{DIM} ○ LED ○ {RESET}"
        led_label = f"{DIM}○ eteinte{RESET}"

    calc = f"""
{FOND_GRIS}{BLANC}  ╔══════════════════════════════════════════╗  {RESET}
{FOND_GRIS}{BLANC}  ║        TEXAS INSTRUMENTS                 ║  {RESET}
{FOND_GRIS}{BLANC}  ║   TI-83 Premium CE - Edition Python      ║  {RESET}
{FOND_GRIS}{BLANC}  ║                                          ║  {RESET}
{FOND_GRIS}{BLANC}  ║   {led}{FOND_GRIS}  {led_label}{FOND_GRIS}                      ║  {RESET}
{FOND_GRIS}{BLANC}  ║                                          ║  {RESET}
{FOND_GRIS}{BLANC}  ║  ┌────────────────────────────────────┐  ║  {RESET}
{FOND_GRIS}{BLANC}  ║  │{FOND_NOIR}                                    {FOND_GRIS}│  ║  {RESET}
{FOND_GRIS}{BLANC}  ║  │{FOND_NOIR}   {CYAN}MODE EXAMEN{FOND_NOIR}                     {FOND_GRIS}│  ║  {RESET}
{FOND_GRIS}{BLANC}  ║  │{FOND_NOIR}                                    {FOND_GRIS}│  ║  {RESET}
{FOND_GRIS}{BLANC}  ║  │{FOND_NOIR}   {ORANGE}Duree : {duree_str}{FOND_NOIR}                  {FOND_GRIS}│  ║  {RESET}
{FOND_GRIS}{BLANC}  ║  │{FOND_NOIR}                                    {FOND_GRIS}│  ║  {RESET}
{FOND_GRIS}{BLANC}  ║  │{FOND_NOIR}   {DIM}Les programmes sont{FOND_NOIR}               {FOND_GRIS}│  ║  {RESET}
{FOND_GRIS}{BLANC}  ║  │{FOND_NOIR}   {DIM}inaccessibles.{FOND_NOIR}                   {FOND_GRIS}│  ║  {RESET}
{FOND_GRIS}{BLANC}  ║  │{FOND_NOIR}                                    {FOND_GRIS}│  ║  {RESET}
{FOND_GRIS}{BLANC}  ║  └────────────────────────────────────┘  ║  {RESET}
{FOND_GRIS}{BLANC}  ║                                          ║  {RESET}
{FOND_GRIS}{BLANC}  ║   ┌──┐ ┌──┐ ┌──┐ ┌──┐ ┌──┐             ║  {RESET}
{FOND_GRIS}{BLANC}  ║   │Y=│ │WN│ │ZM│ │TR│ │GR│             ║  {RESET}
{FOND_GRIS}{BLANC}  ║   └──┘ └──┘ └──┘ └──┘ └──┘             ║  {RESET}
{FOND_GRIS}{BLANC}  ║                                          ║  {RESET}
{FOND_GRIS}{BLANC}  ║   [7] [8] [9]  [×] [÷]                  ║  {RESET}
{FOND_GRIS}{BLANC}  ║   [4] [5] [6]  [+] [-]                  ║  {RESET}
{FOND_GRIS}{BLANC}  ║   [1] [2] [3]  [(] [)]                  ║  {RESET}
{FOND_GRIS}{BLANC}  ║   [0] [.] [(-)] [ENTER]                 ║  {RESET}
{FOND_GRIS}{BLANC}  ║                                          ║  {RESET}
{FOND_GRIS}{BLANC}  ╚══════════════════════════════════════════╝  {RESET}
"""
    print(calc)


def simuler_mode_examen():
    """Simule le clignotement LED du mode examen TI-83 Premium CE.

    Cycle reel de la LED :
      - Phase demarrage (10 premieres secondes) : clignote vite (0.3s ON / 0.3s OFF)
      - Phase regime : clignote lent (1s ON / 3s OFF)
    """
    heure_debut = datetime.datetime.now()
    actif = True

    # Thread pour detecter l'appui sur Entree (arret)
    stop_event = threading.Event()

    def attendre_stop():
        input()
        stop_event.set()

    t = threading.Thread(target=attendre_stop, daemon=True)
    t.start()

    effacer()
    print(f"\n  {ORANGE}{GRAS}SIMULATEUR MODE EXAMEN - TI-83 Premium CE{RESET}")
    print(f"  {DIM}Appuyez sur Entree pour desactiver le mode examen...{RESET}")
    time.sleep(1)

    cycle = 0
    while not stop_event.is_set():
        delta = datetime.datetime.now() - heure_debut
        secondes_total = int(delta.total_seconds())
        heures, reste = divmod(secondes_total, 3600)
        minutes, secs = divmod(reste, 60)
        duree_str = f"{heures:02d}:{minutes:02d}:{secs:02d}"

        # Phase demarrage : clignotement rapide
        if secondes_total < 10:
            on_time = 0.3
            off_time = 0.3
        else:
            # Phase regime : clignotement lent (comme la vraie TI)
            on_time = 1.0
            off_time = 3.0

        # LED allumee
        effacer()
        print(f"\n  {ORANGE}{GRAS}SIMULATEUR MODE EXAMEN - TI-83 Premium CE{RESET}")
        print(f"  {DIM}Appuyez sur Entree pour desactiver le mode examen...{RESET}")
        dessiner_calculatrice(True, duree_str, phase="examen")

        # Attendre on_time ou stop
        if stop_event.wait(timeout=on_time):
            break

        # LED eteinte
        delta = datetime.datetime.now() - heure_debut
        secondes_total = int(delta.total_seconds())
        heures, reste = divmod(secondes_total, 3600)
        minutes, secs = divmod(reste, 60)
        duree_str = f"{heures:02d}:{minutes:02d}:{secs:02d}"

        effacer()
        print(f"\n  {ORANGE}{GRAS}SIMULATEUR MODE EXAMEN - TI-83 Premium CE{RESET}")
        print(f"  {DIM}Appuyez sur Entree pour desactiver le mode examen...{RESET}")
        dessiner_calculatrice(False, duree_str, phase="examen")

        # Attendre off_time ou stop
        if stop_event.wait(timeout=off_time):
            break

        cycle += 1

    # --- Sequence de desactivation ---
    duree_finale = datetime.datetime.now() - heure_debut
    secondes_total = int(duree_finale.total_seconds())
    heures, reste = divmod(secondes_total, 3600)
    minutes, secs = divmod(reste, 60)
    duree_str = f"{heures:02d}:{minutes:02d}:{secs:02d}"

    # LED verte pendant 2 secondes (comme la vraie TI)
    for _ in range(3):
        effacer()
        print(f"\n  {VERT}{GRAS}DESACTIVATION DU MODE EXAMEN...{RESET}")
        print(f"  {DIM}Connexion USB detectee{RESET}")
        dessiner_calculatrice(True, duree_str, phase="desactivation")
        time.sleep(0.5)
        effacer()
        print(f"\n  {VERT}{GRAS}DESACTIVATION DU MODE EXAMEN...{RESET}")
        print(f"  {DIM}Connexion USB detectee{RESET}")
        dessiner_calculatrice(False, duree_str, phase="off")
        time.sleep(0.3)

    # LED eteinte
    effacer()
    print(f"\n  {VERT}{GRAS}MODE EXAMEN DESACTIVE{RESET}")
    print(f"  {BLANC}Duree totale : {JAUNE}{duree_str}{RESET}")
    dessiner_calculatrice(False, duree_str, phase="off")
    print(f"  {VERT}La calculatrice est de retour en mode normal.{RESET}\n")


def main():
    if os.name == "nt":
        os.system("")  # Active les codes ANSI sur Windows

    effacer()
    print(f"""
  {FOND_GRIS}{BLANC}{'=' * 50}{RESET}
  {FOND_GRIS}{GRAS}{BLANC}{'TI-83 Premium CE - Edition Python':^50}{RESET}
  {FOND_GRIS}{CYAN}{'Simulateur LED Mode Examen':^50}{RESET}
  {FOND_GRIS}{DIM}{BLANC}{'Demonstratif - TP':^50}{RESET}
  {FOND_GRIS}{BLANC}{'=' * 50}{RESET}

  {BLANC}Ce script simule le clignotement de la LED orange
  du mode examen, exactement comme sur la vraie TI-83.{RESET}

  {JAUNE}Cycle de la LED :{RESET}
    {ORANGE}●{RESET} Demarrage : clignotement rapide (0.3s)
    {ORANGE}●{RESET} Regime    : 1s allumee / 3s eteinte

  {CYAN}Appuyez sur Entree pour activer le mode examen...{RESET}
""")
    input(f"  > ")

    simuler_mode_examen()


if __name__ == "__main__":
    main()
