# Control Operativo & SLA — Salesforce Lightning & Pipeline de Datos

Solución integral de seguimiento operativo y control de acuerdos de nivel de servicio (SLA) sobre el objeto estándar `Case` en Salesforce Lightning Experience, respaldada por un pipeline de generación/preparación de datos sintéticos e ingesta masiva.

## Objetivo de Negocio
Centralizar la visibilidad operativa de incidencias y solicitudes para medir tiempos de atención, identificar registros vencidos o sin fecha límite de SLA y analizar la distribución de casos por prioridad, estado y cumplimiento.

## Arquitectura y Flujo de Trabajo
1. **Generación y preparación de datos sintéticos:** Creación y depuración de lotes de casos en formato CSV (`casos_prueba_salesforce.csv`) simulando categorías operativas, prioridades y marcas de tiempo.
2. **Ingesta de datos:** Carga de registros hacia Salesforce mediante `dataloader.io` sobre el objeto `Case`.
3. **Modelo de datos y reglas:** Extensión de `Case` con campos personalizados de SLA (`Categoria_Incidencia__c`, `Fecha_Limite_SLA__c`, `Tiempo_Resolucion_Horas__c`, `Cumplimiento_SLA__c`) y validaciones de integridad.
4. **Automatización declarativa:** Flow activo encargado de calcular y asignar `Fecha_Limite_SLA__c` según la prioridad/reglas definidas al crear o actualizar casos.
5. **Depuración de fórmulas y analítica:** Fórmula de `Tiempo de Resolución` con validación de valores vacíos (`ISBLANK`) y cotas seguras (`MAX`) para evitar métricas negativas o inconsistentes en reportes.
6. **Capa de visualización:** Aplicación Lightning **Control Operativo & SLA**, reporte agrupado (`Monitoreo Operativo y SLA de Casos` / `Casos por Cumplimiento SLA`) y **Tablero Control Operativo & SLA**.

## Estructura Sugerida del Repositorio
* `force-app/main/default/` — Metadatos exportados de Salesforce (campos de `Case`, Flow, aplicación Lightning, reportes y tablero).
* `data/` o `scripts/` — Dataset sintético en CSV y script de generación/limpieza de datos.
* `docs/images/` — Capturas de la aplicación Lightning, ficha de caso, reportes y tablero.
* `README.md` — Documentación técnica y de negocio del proyecto.
