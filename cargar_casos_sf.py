import pandas as pd
from simple_salesforce import Salesforce

# 1. Conexión directa a tu My Domain para evitar el timeout 504
sf = Salesforce(
    username="TU_USUARIO",
    password="TU_PASSWORD",
    security_token="TU_SECURITY_TOKEN",
    domain="orgfarm-47edb77992-dev-ed.develop.my",
)

# 2. Leer el lote de 50 casos
df = pd.read_csv("lote_50_casos.csv")

# 3. Insertar registros en el objeto Case
exitosos = 0
errores = []

for idx, fila in df.iterrows():
    registro = {
        "Subject": fila["Subject"],
        "Status": fila["Status"],
        "Priority": fila["Priority"],
        "Origin": fila["Origin"],
        "Categoria_Incidencia__c": fila["Categoria_Incidencia__c"],
        "Description": fila["Description"],
    }
    try:
        sf.Case.create(registro)
        exitosos += 1
    except Exception as e:
        errores.append((idx + 1, str(e)))

print(f"Carga finalizada: {exitosos} casos creados correctamente.")
if errores:
    print(f"Registros bloqueados/con error ({len(errores)}):")
    for err in errores[:5]:
        print("  Fila", err[0], "->", err[1])