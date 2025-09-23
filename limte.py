# Temperatura inicial del café
temperatura = 90  # El café recién servido está a 90 °C
# Temperatura ambiente (límite al que se acercará)
ambiente = 25     # El entorno está a 25 °C
# Paso inicial: cuánto baja la temperatura por minuto
paso = 0.5        # Al principio, baja rápido
# Contador de minutos
minuto = 0        # Empezamos en el minuto 0
# Bucle: mientras el café esté más caliente que el ambiente + margen
while temperatura > ambiente + 0.1:
    
    # Mostrar el minuto actual y la temperatura del café
    print("Minuto", minuto, "→ Temperatura:", round(temperatura, 2), "°C")
    # Calcular la diferencia entre la temperatura actual y la ambiente
    diferencia = temperatura - ambiente
    # Simular enfriamiento: baja más lento conforme se acerca al ambiente
    temperatura = temperatura - paso * (diferencia / 10)
    # Avanzar al siguiente minuto
    minuto = minuto + 1
