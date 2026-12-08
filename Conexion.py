from mysql import connector

def Conectar():
    return connector.connect(user="usuario_poo2",
                            password="asdf1234",
                            port="3306",
                            host="127.0.0.1",
                            database="bd_echotech",
                            buffered=True)