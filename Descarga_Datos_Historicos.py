import yfinance as yf
from datetime import datetime, timedelta
import os


# Definimos nuestras variables

ticker="AAPL"
fecha_inicial="2023-01-01"
fecha_final="2025-01-01"

##  Descaragamos los datos desde yfinance

datos= yf.download(tickers=ticker,start=fecha_inicial, end=fecha_final,auto_adjust=False)

# Imprimimos los datos
print("Datos históricos de {}".format(ticker))
print("\n")
print(datos.head)


# Guardamos los datos

if not os.path.isdir("../datos"):
    os.mkdir("../datos")
datos.to_csv("../datos/datos_historicos.csv")

## Intervalos de tiempo

# imprimimos la paridad USD-EUR
fecha_final_1m=datetime.now()
fecha_inicial_1m=fecha_final_1m-timedelta(days=7)

divisa_intervalo_1m=yf.download(tickers="EURUSD=X",start=fecha_inicial_1m,end=fecha_final_1m, interval="1m", auto_adjust=False)
#imprimiendo
print("Descarga de datos de 1 minuto")
print("\n")
print(divisa_intervalo_1m.head(10))

# Ejemplo 2, descarga de archivos de 15 minutos

fecha_final= datetime.now()
fecha_inicial= fecha_final - timedelta(days=30)
fecha_final= fecha_final.strftime("%Y-%m-%d")
fecha_inicial=fecha_inicial.strftime("%Y-%m-%d")

intervalo_15=yf.download(tickers="BTC",start=fecha_inicial,end=fecha_final, interval="15m",auto_adjust=False)

print("Descarga de datos de BTC cada 15 minutos")
print("\n")
print(intervalo_15.head(12))

# Ejempplo 3, descarga de datos de petroleo cada día

intervalo_1d=yf.download(tickers="CL=F",start="2015-01-01",end="2025-01-01", auto_adjust=False)

print("Descarga de datos del petróleo cada día")
print("\n")
print(intervalo_1d.head(12))

# Ejemplo 4, descarga TODOS los datos históricos para un instrumento

accion = yf.Ticker(ticker=ticker)
accion_hist=accion.history(period="max", end= datetime.now(),interval="1d")

print("Datos históricos completos de AAPL")
print("\n")
print(accion_hist.head())

# Veamos los dividendos de AAPL

print(accion_hist["Dividends"][accion_hist["Dividends"]!=0.0])

# Ahora los splits
print(accion_hist["Stock Splits"][accion_hist["Stock Splits"]!=0.0])


