from datetime import datetime
from meteostat import Point, Hourly, Daily
import pandas as pd
from sqlalchemy import create_engine

# --- Step 1: 設定地點 (台中西區) 與時間 ---
# 座標: 24.14, 120.66, 海拔約 10m
location = Point(24.14, 120.66, 10)
start = datetime(2020, 1, 1)
end = datetime(2025, 12, 31)

# --- Step 2: 抓取資料 ---
# 這裡以每日資料 (Daily) 為例，包含溫度 (temp) 與相對濕度 (rhum)
data = Daily(location, start, end)
df = data.fetch()

# 只保留需要的欄位：平均氣溫 (tavg)、濕度 (rhum)
# 注意：Meteostat 的 Daily 資料有時不含 rhum，若需精確濕度建議改用 Hourly
df = df[['tavg', 'rhum']]
df.reset_index(inplace=True) # 將日期索引轉為欄位

# --- Step 3: 連線至 Azure SQL Database ---
# 請替換為你的 Azure SQL 伺服器資訊
server = 'zoozoo2655.database.windows.net'
database = 'free-sql-db-8183410'
username = 'sqladmin'
password = '!Steven26555566'
driver = '{ODBC Driver 17 for SQL Server}'

params = f"DRIVER={driver};SERVER={server};PORT=1433;DATABASE={database};UID={username};PWD={password}"
engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")

# --- Step 4: 存入資料庫 ---
# if_exists='append' 代表附加資料，'replace' 代表覆蓋舊表
df.to_sql('Taichung_Weather', engine, if_exists='replace', index=False)

print("資料已成功存入 Azure SQL Database")