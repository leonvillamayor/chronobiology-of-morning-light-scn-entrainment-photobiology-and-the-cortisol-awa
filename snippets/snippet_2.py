# Pseudocódigo de la cascada de transducción (simplificada)
def morning_light_cascade(irradiance_lux, duration_min, wavelength_nm):
    # 1. Activación melanopsina (pico ~480 nm, ancho ~50 nm)
    opsin_activation = melanopsin_spectral_sensitivity(wavelength_nm) \
                       * michaelis_menten(irradiance_lux, Km=15)
    # 2. Frecuencia de descarga ipRGC (sostenida, integra irradiancia)
    firing_rate = integrate(opsin_activation, minutes=duration_min)
    # 3. Liberación glutamato + PACAP en SCN core
    scn_phase_shift = PRC(phase_now) * firing_rate
    # 4. Reajuste Per1/Per2 y acoplamiento AVP-VIP
    new_phase = clock_transcriptional_loop(scn_phase_shift)
    # 5. Outputs en cascada
    cort_will_release = drive_HPA(new_phase, amplitude_cortisol_awakening)
    pineal_melatonin_will_drop = suppress_pineal(new_phase)
    sympathetic_tone = increase_autonomic_tone(new_phase, branch="sympathetic")
    return dict(cortisol_awakening=cort_will_release,
                melatonin_suppression=pineal_melatonin_will_drop,
                sympathetic=sympathetic_tone)