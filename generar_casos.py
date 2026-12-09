import random
from datetime import datetime, timedelta
import pandas as pd

# Semilla para reproducibilidad
random.seed(42)

NUM_CASOS = 400

categorias = [
    "Falla Técnica / Sistema",
    "Acceso y Permisos",
    "Facturación / Pagos",
    "Consulta Operativa",
    "Solicitud de Cambio",
]

prioridades = ["High", "Medium", "Low"]
pesos_prioridad = [0.25, 0.45, 0.30]

estados = ["New", "Working", "Escalated", "Closed"]
pesos_estados = [0.15, 0.25, 0.10, 0.50]

origenes = ["Phone", "Email", "Web"]

asuntos_por_categoria = {
    "Falla Técnica / Sistema": [
        "Error al consultar reporte operativo en plataforma",
        "Latencia elevada en sincronización de registros",
        "Falla intermitente al exportar información a CSV",
        "Bloqueo de sesión al generar resumen diario",
    ],
    "Acceso y Permisos": [
        "Solicitud de restablecimiento de credenciales de usuario",
        "Ajuste de permisos de lectura en módulo de consultas",
        "Bloqueo de cuenta tras intentos fallidos de ingreso",
        "Alta de perfil operativo para nuevo integrante",
    ],
    "Facturación / Pagos": [
        "Aclaración de saldo en estado de cuenta mensual",
        "Solicitud de reenvío de comprobante fiscal vigente",
        "Diferencia detectada en desglose de cargos operativos",
        "Validación de estatus de pago aplicado en sistema",
    ],
    "Consulta Operativa": [
        "Verificación de estatus de seguimiento de incidencia",
        "Consulta de criterios de clasificación de prioridad",
        "Revisión de tiempos de atención en cola de servicio",
        "Confirmación de reglas de cierre de ticket operativo",
    ],
    "Solicitud de Cambio": [
        "Actualización de catálogo de motivos de atención",
        "Ajuste de campo informativo en vista de registro",
        "Incorporación de filtro adicional en reporte semanal",
        "Modificación de etiqueta operativa en formulario",
    ],
}

descripciones_validas = [
    "Se reporta incidencia operativa recurrente que requiere revisión detallada del equipo de soporte para validar causa raíz.",
    "El usuario indica afectación en el flujo diario y solicita diagnóstico técnico junto con seguimiento hasta su resolución.",
    "Caso registrado con evidencia inicial del comportamiento observado; se requiere validar configuración y registrar hallazgos.",
    "Incidencia documentada por operación con impacto en tiempos de respuesta; se solicita atención y cierre controlado.",
]

descripciones_cortas = [
    "Revisar dato",
    "Detalle menor",
    "Validar caso",
]

fecha_base = datetime.now() - timedelta(days=30)
registros = []

for i in range(1, NUM_CASOS + 1):
    numero_simulado = f"SIM-{10000 + i}"
    categoria = random.choice(categorias)
    prioridad = random.choices(prioridades, weights=pesos_prioridad, k=1)[0]
    estado = random.choices(estados, weights=pesos_estados, k=1)[0]
    origen = random.choice(origenes)
    asunto = random.choice(asuntos_por_categoria[categoria])

    # Fecha de creación en los últimos 30 días
    minutos_aleatorios = random.randint(0, 30 * 24 * 60)
    fecha_creacion = fecha_base + timedelta(minutes=minutos_aleatorios)

    # Regla de calidad: en prioridad High siempre ponemos descripción >= 20 caracteres
    # para que cumpla Descripcion_Minima_Alta_Prioridad al cargar.
    if prioridad == "High":
        descripcion = random.choice(descripciones_validas)
    else:
        # 10% de casos no-High con descripción corta para probar Data Hygiene / limpieza
        if random.random() < 0.10:
            descripcion = random.choice(descripciones_cortas)
        else:
            descripcion = random.choice(descripciones_validas)

    # Si el estado es Closed, definimos fecha de cierre posterior a la creación
    if estado == "Closed":
        horas_resolucion = round(random.uniform(1.5, 96.0), 2)
        fecha_cierre = fecha_creacion + timedelta(hours=horas_resolucion)
        # Evitar fechas futuras respecto a fecha_base + 30 días
        limite_superior = fecha_base + timedelta(days=30)
        if fecha_cierre > limite_superior:
            fecha_cierre = limite_superior
    else:
        fecha_cierre = ""

    registros.append(
        {
            "Referencia_Simulada": numero_simulado,
            "Subject": asunto,
            "Status": estado,
            "Priority": prioridad,
            "Origin": origen,
            "Categoria_Incidencia__c": categoria,
            "Description": descripcion,
            "Fecha_Creacion_Simulada": fecha_creacion.strftime("%Y-%m-%d %H:%M:%S"),
            "Fecha_Cierre_Simulada": (
                fecha_cierre.strftime("%Y-%m-%d %H:%M:%S")
                if fecha_cierre != ""
                else ""
            ),
        }
    )

df_casos = pd.DataFrame(registros)
archivo_salida = "casos_prueba_salesforce.csv"
df_casos.to_csv(archivo_salida, index=False, encoding="utf-8-sig")

print(f"Archivo generado correctamente: {archivo_salida} ({len(df_casos)} filas)")
print(df_casos[["Priority", "Status", "Categoria_Incidencia__c"]].value_counts().head(10))