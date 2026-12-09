import pandas as pd

df = pd.read_csv("casos_prueba_salesforce.csv").head(50)
columnas_sf = [
    "Subject",
    "Status",
    "Priority",
    "Origin",
    "Categoria_Incidencia__c",
    "Description",
]
df[columnas_sf].to_csv("lote_50_casos.csv", index=False, encoding="utf-8-sig")
print("Listo: lote_50_casos.csv creado con", len(df), "filas.")