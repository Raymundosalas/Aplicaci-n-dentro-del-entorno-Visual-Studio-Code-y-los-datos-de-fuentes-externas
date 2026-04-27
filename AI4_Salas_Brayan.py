import pandas as pd

# Leer archivo CSV
datos = pd.read_csv("ventas.csv")

# Mostrar datos
print("DATOS DEL ARCHIVO")
print(datos)

# Primeros registros
print("\nPRIMEROS 5 REGISTROS")
print(datos.head())

# Información general
print("\nINFORMACIÓN")
print(datos.info())

# Estadísticas básicas
print("\nESTADÍSTICAS")
print(datos.describe())

# Promedio de ventas
print("\nPROMEDIO:")
print(datos["Ventas"].mean())

# Suma total de ventas
print("\nTOTAL:")
print(datos["Ventas"].sum())

# Valor máximo
print("\nMÁXIMO:")
print(datos["Ventas"].max())

# Valor mínimo
print("\nMÍNIMO:")
print(datos["Ventas"].min())

# Agrupar por producto
print("\nVENTAS POR PRODUCTO")
print(datos.groupby("Producto")["Ventas"].sum())

# Ordenar ventas
print("\nORDENADO")
print(datos.sort_values(by="Ventas", ascending=False))
