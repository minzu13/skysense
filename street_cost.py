def edge_cost(time_s, heat, hazard, w_time, w_heat, w_hazard):
    """Costul unei strazi, in 'secunde echivalente'.

    time_s: timpul de parcurgere, in secunde (>= 0)
    heat:   intensitatea caldurii, intre 0 (racoros) si 1 (foarte cald)
    hazard: penalizare de pericol, in secunde echivalente (>= 0)
    w_*:    greutatile alese de utilizator (>= 0)
    """
    if min(time_s, heat, hazard, w_time, w_heat, w_hazard) < 0:
        raise ValueError("valorile si greutatile nu pot fi negative")
    if heat > 1:
        raise ValueError("heat trebuie sa fie intre 0 si 1")
    heat_dose = heat * time_s      # caldura inmultita cu timpul petrecut
    return w_time * time_s + w_heat * heat_dose + w_hazard * hazard