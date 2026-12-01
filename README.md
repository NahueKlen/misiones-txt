# Percepciones de Misiones

Herramientas para corregir archivos TXT de percepciones de Misiones con un conversor web y un script en Python.

## Usar el conversor web

1. Descargá [`index_misiones.html`](index_misiones.html) y abrilo en el navegador.
2. Arrastrá el TXT original al recuadro o hacé clic para seleccionarlo.
3. Revisá la cantidad de registros procesados, las correcciones de régimen y jurisdicción y el importe total.
4. Hacé clic en **Descargar TXT procesado**. El conversor genera una copia con el sufijo `_procesado.TXT`.

El procesamiento se realiza en el navegador. También podés alternar entre modo claro y oscuro.

## Qué cambia en el TXT

El archivo de entrada usa comas como separador de campos. En los registros con la estructura esperada, el programa:

- Cambia `914,014` por `014,914` en las columnas 10 y 11 cuando el régimen y la jurisdicción están invertidos.
- Agrega al final el último carácter de la columna 2. Por ejemplo, de `001` toma `1`.
- Agrega un identificador formado por ese carácter y los valores de las columnas 3 y 4. Por ejemplo, `1` + `A` + `000600009294` da `1A000600009294`.
- Suma los importes de la columna 9 para mostrar el total.

Procesá cada TXT original una sola vez. Si volvés a cargar una salida procesada, se vuelven a añadir los dos campos finales.

## Usar el script en Python

1. Descargá [`para_misiones.py`](para_misiones.py) y colocá una copia del TXT original en la misma carpeta.
2. En el script, reemplazá el nombre del TXT en las dos llamadas a `open(...)` por el nombre de esa copia.
3. Abrí una terminal en esa carpeta y ejecutá:

   ```bash
   python para_misiones.py
   ```

El script muestra el importe total en la terminal y sobrescribe el TXT indicado. Usá una copia para conservar el original.
