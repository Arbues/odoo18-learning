# 01. Descripción General del Proyecto: AJEMEX BBVA Import

## Objetivo
Automatizar la carga de extractos bancarios de BBVA (formato TXT plano) en Odoo 18, transformando líneas de texto crudo en asientos contables (`account.move`) válidos, con control de duplicados y mapeo automático de naturalezas contables.

## Componentes Principales
- **Módulo Odoo:** `ajemex_bbva_import`
- **Versión Soportada:** Odoo 18.0 (Community/Enterprise)
- **Localización:** Preparado para México (MXN), actualmente probado en entorno PEN.

## Flujo de Trabajo
1. El usuario accede a **Contabilidad > AJEMEX > 1. Importar Extracto (TXT)**.
2. Pega el contenido del archivo TXT proporcionado por BBVA.
3. El sistema valida el formato (líneas que inician con '2').
4. Se procesan los montos y referencias.
5. Se crean asientos en estado **Borrador** para revisión manual.
6. El sistema redirige automáticamente a la vista de los registros creados.
