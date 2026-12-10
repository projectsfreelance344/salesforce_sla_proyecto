# 📊 Control Operativo & SLA — Salesforce Lightning & Pipeline de Datos

Solución de seguimiento operativo y control de acuerdos de nivel de servicio (SLA) sobre el objeto estándar `Case` en **Salesforce Lightning Experience**, integrada con un pipeline de generación, preparación y carga de datos sintéticos en Python.

*Nota:* Este proyecto utiliza datos sintéticos generados con fines demostrativos para ilustrar el flujo de ingesta, automatización y analítica operativa.

---

## 🎯 Caso de Uso

Los equipos operativos y de soporte suelen enfrentar falta de visibilidad consolidada sobre el estado y prioridad de sus casos, fechas límite de SLA sin calcular o métricas distorsionadas en registros históricos cerrados. Este proyecto centraliza la generación de datos de prueba, la ingesta hacia Salesforce, el cálculo de SLA mediante Flow y la visualización ejecutiva en un tablero de control.

---

## ✅ La Solución

Un flujo de extremo a extremo que combina preparación de datos y configuración en Salesforce Lightning:
- **Generación y depuración de datos sintéticos:** Creación de casos de prueba en CSV y preparación de lotes controlados (`lote_50_casos.csv`) con categorías operativas, prioridades y marcas de tiempo.
- **Carga hacia Salesforce:** Inserción de registros sobre `Case` mediante `cargar_casos_sf.py` (con credenciales parametrizadas/marcadores sin secretos) y `dataloader.io`.
- **Modelo de datos y automatización:** Campos personalizados de SLA (`Categoria_Incidencia__c`, `Fecha_Limite_SLA__c`, `Tiempo_Resolucion_Horas__c`, `Cumplimiento_SLA__c`) y un **Flow** activo para calcular fechas límite según prioridad.
- **Calidad de datos y analítica:** Fórmula de `Tiempo de Resolución` con validación de vacíos (`ISBLANK`) y cotas (`MAX`), acompañada de la aplicación **Control Operativo & SLA**, reportes agrupados y el **Tablero Control Operativo & SLA**.

---

## 🏗️ Arquitectura del Proyecto

```text
salesforce_sla_proyecto/
├── generar_casos.py              # Generación de datos sintéticos de casos operativos
├── preparar_lote.py              # Limpieza, formato y armado de lotes para carga
├── cargar_casos_sf.py            # Carga de registros hacia Salesforce Case (sin secretos)
├── casos_prueba_salesforce.csv   # Dataset sintético base de casos de prueba
├── lote_50_casos.csv             # Lote preparado de 50 casos para ingesta
├── .gitignore                    # Exclusión de archivos locales, entornos y secretos
└── README.md                     # Documentación técnica y de negocio del proyecto

---

## 🖼️ Vista Previa

- **Tablero `Control Operativo & SLA`:**  
  ![Tablero Control Operativo y SLA](docs/images/Captura%20de%20pantalla%202026-12-09%20211645.png)

- **Reporte `Monitoreo Operativo y SLA de Casos`:**  
  ![Reporte Monitoreo Operativo y SLA de Casos](docs/images/Captura%20de%20pantalla%202026-12-09%20211719.png)
