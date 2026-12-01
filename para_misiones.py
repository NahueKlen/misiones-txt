# Abrimos el archivo en modo lectura ("r")
with open("Percepv_30552328430_052026.TXT", "r", encoding="utf-8") as f:

    # Leemos todas las líneas del archivo
    lineas = f.readlines()

    # Creamos una lista vacía donde vamos a guardar las líneas modificadas
    lineas_nuevas = []

    # Variable para acumular el monto total
    monto_total = 0


    # Recorremos todas las líneas del archivo
    for linea in lineas:

        # Quitamos el salto de línea
        linea = linea.rstrip("\n")

        # Separamos la línea usando la coma
        lineas_separadas = linea.split(",")


        # -----------------------------
        # RÉGIMEN Y JURISDICCIÓN
        # -----------------------------

        regimen = lineas_separadas[9].strip()
        jurisdiccion = lineas_separadas[10].strip()


        # Corregir si están invertidos
        if regimen == "914" and jurisdiccion == "014":
            lineas_separadas[9] = "014"
            lineas_separadas[10] = "914"


        # -----------------------------
        # DATOS PARA AGREGAR
        # -----------------------------

        agregar1 = lineas_separadas[1]
        agregar2 = lineas_separadas[2]
        agregar3 = lineas_separadas[3]


        # 001 → 1
        lineas_separadas.append(agregar1[-1])


        # 1 + A + 000600009294
        # = 1A000600009294
        lineas_separadas.append(
            agregar1[-1] + agregar2 + agregar3
        )


        # -----------------------------
        # CALCULAR MONTO
        # -----------------------------

        # Obtenemos el campo [8]
        monto = float(lineas_separadas[8].strip())

        # Lo acumulamos
        monto_total += monto


        # -----------------------------
        # ARMAR NUEVA LÍNEA
        # -----------------------------

        nueva_linea = ",".join(lineas_separadas)

        lineas_nuevas.append(nueva_linea + "\n")


# -----------------------------
# MOSTRAR MONTO TOTAL
# -----------------------------

print(f"El monto total es: {monto_total:.2f}")


# -----------------------------
# GUARDAR ARCHIVO
# -----------------------------

with open("Percepv_30552328430_052026.TXT", "w", encoding="utf-8") as f:

    f.writelines(lineas_nuevas)