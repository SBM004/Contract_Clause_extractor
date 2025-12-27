...existing code...import mysql.connector
from ..config import settings

conn = mysql.connector.connect(
    database=settings.DB_NAME,
    user=settings.DB_USER,
    password=settings.DB_PASSWORD,
    host=settings.DB_HOST,
    port=settings.DB_PORT
)


# cursor=conn.cursor(buffered=True)

# cursor.execute("SHOW TABLES")
# version = cursor.fetchone()
# print("Database version:", version)

# conn.close()
