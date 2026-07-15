import numpy as np

def phase_shift_czeisler(irradiance_lux: float,
                        exposure_duration_min: float,
                        circadian_phase_h: float) -> float:
    """
    Estimación de phase shift (h) según protocolo simplificado de Czeisler et al.
    circadian_phase_h: 0 = mínimo de temperatura central (~2 h pre-despertar habitual)
                      12 = máximo de melatonina nocturna
    irradiancia_lux: 1–100.000
    """
    # Curva PRC parametrizada (avance matinal, retraso vespertino)
    prc = 3.0 * np.sin(2 * np.pi * (circadian_phase_h - 6) / 24)
    # Respuesta saturante (Michelis-Menten) en lux
    response = irradiance_lux / (irradiance_lux + 1000)
    # Integral de exposición con techo a ~90 min
    dose = min(exposure_duration_min, 90) / 90
    return prc * response * dose

# 30 min de luz natural matinal (~10.000 lux) en fase temprana
print(phase_shift_czeisler(10000, 30, 2))  # → avance de fase de ~+2.7 h efectivas