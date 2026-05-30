# 04. Manual de Operación y Pruebas

## Cómo Importar
1. Abrir **Contabilidad > AJEMEX > 1. Importar Extracto (TXT)**.
2. Seleccionar el **Diario Bancario** (ej. BBVA Manual).
3. **Modo Pruebas:** Activar si se desea re-importar datos ya procesados anteriormente.
4. Pegar el texto y presionar **Procesar Importación**.

## Verificación de Resultados
- Tras la importación, el sistema abrirá una lista de los asientos creados.
- Entrar a un asiento y verificar la pestaña **Apuntes Contables**.
- El Debe/Haber debe coincidir con el signo del TXT (Cargos al Debe, Abonos al Haber).

## Solución de Problemas Comunes
- **"No veo la pestaña Apuntes Contables":** Refrescar el navegador (F5). El sistema ya tiene aplicados los permisos necesarios.
- **"El botón Facturación me lleva al importador":** Esto ya fue corregido moviendo la secuencia al final (99). Si persiste, limpiar caché de Odoo.
