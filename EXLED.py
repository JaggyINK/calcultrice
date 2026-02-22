# EXLED.py
# Simulateur LED Mode Examen
# Pour TI-83 Premium CE Python
# Necessite OS 5.5+ (module ti_draw)
from ti_draw import *
import ti_system as ts
import time

# Ecran 320x240
W = 320
H = 240
CX = W // 2

def fond():
    set_color(25, 25, 35)
    fill_rect(0, 0, W, H)
    # Cadre
    set_color(80, 80, 80)
    draw_rect(5, 5, W - 10, H - 10)
    draw_rect(6, 6, W - 12, H - 12)
    # Titre
    set_color(180, 180, 180)
    draw_text(65, 75, "TI-83 Premium CE")
    # Mode examen
    set_color(255, 255, 255)
    draw_text(80, 100, "MODE EXAMEN")
    # Label LED
    set_color(255, 165, 0)
    draw_text(CX - 10, 55, "LED")
    # Instructions
    set_color(100, 100, 100)
    draw_text(40, 200, "[on] = desactiver examen")

def led_on():
    # Halo
    set_color(100, 60, 0)
    fill_circle(CX, 30, 20)
    set_color(180, 100, 0)
    fill_circle(CX, 30, 16)
    # LED orange
    set_color(255, 140, 0)
    fill_circle(CX, 30, 12)
    # Reflet
    set_color(255, 220, 100)
    fill_circle(CX - 3, 27, 3)

def led_off():
    # Effacer halo
    set_color(25, 25, 35)
    fill_circle(CX, 30, 20)
    # LED eteinte
    set_color(55, 45, 35)
    fill_circle(CX, 30, 12)
    # Contour
    set_color(80, 65, 50)
    draw_circle(CX, 30, 12)

def led_verte():
    set_color(25, 25, 35)
    fill_circle(CX, 30, 20)
    set_color(0, 180, 0)
    fill_circle(CX, 30, 12)
    set_color(100, 255, 100)
    fill_circle(CX - 3, 27, 3)

def chrono(t):
    m = int(t) // 60
    s = int(t) % 60
    txt = "{:02d}:{:02d}".format(m, s)
    set_color(25, 25, 35)
    fill_rect(100, 120, 130, 30)
    set_color(255, 165, 0)
    draw_text(120, 143, txt)

# --- Demarrage ---
clear()
fond()

debut = time.monotonic()

while not ts.escape():
    t = time.monotonic() - debut
    chrono(t)

    # Phase rapide 10s puis lente
    if t < 10:
        on_t = 0.3
        off_t = 0.3
    else:
        on_t = 1.0
        off_t = 3.0

    led_on()
    time.sleep(on_t)

    if ts.escape():
        break

    chrono(time.monotonic() - debut)
    led_off()
    time.sleep(off_t)

# --- Desactivation ---
t = time.monotonic() - debut
chrono(t)

# LED verte = confirmation
for i in range(4):
    led_verte()
    time.sleep(0.3)
    led_off()
    time.sleep(0.2)

# Message final
set_color(25, 25, 35)
fill_rect(50, 85, 220, 30)
set_color(0, 255, 0)
draw_text(55, 105, "EXAMEN DESACTIVE")
led_verte()
time.sleep(3)
clear()
