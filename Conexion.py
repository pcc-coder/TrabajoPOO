import os

from mysql import connector

def Conectar():
    return connector.connect(user=str(os.environ.get("usuario_sql")),
                            password=str(os.environ.get("password_sql")),
                            port="3306",
                            host="127.0.0.1",
                            database="bd_echotech",
                            buffered=True)