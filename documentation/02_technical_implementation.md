# 02. Implementación Técnica y Mapeos

## Estructura de Datos (BBVA TXT)
El parseo se realiza mediante slicing de strings fijo:
- **Referencia Bancaria:** Posiciones 11 a 26.
- **Concepto/Glosa:** Posiciones 26 a 88.
- **Monto:** Posiciones 90 a 105 (se divide entre 100 para decimales).
- **Signo Operación:** Posición 121.
- **Fecha:** Posiciones 128 a 136 (Formato AAAAMMDD).

## Lógica de Signos y Naturaleza
Se mapean los códigos de BBVA a Débito/Crédito:
- **Negativos (Abonos/Salidas):** Signos `N` o `P`.
- **Positivos (Cargos/Entradas):** Signos `C`, `T` o `A`.

## Control de Duplicados (Hashing)
Para evitar doble contabilidad, se genera un hash MD5 único por cada línea:
`md5(ID_Diario + Fecha + Referencia + Monto + Signo)`
Este hash se almacena en el campo técnico `bbva_import_hash` del modelo `account.move`.

## Modo Pruebas
Se implementó un bypass lógico (`test_mode`) que permite ignorar la validación del hash para facilitar pruebas repetitivas con los mismos datos.
