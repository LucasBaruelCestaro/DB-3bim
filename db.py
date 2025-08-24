import mysql.connector

def conectar():
    return mysql.connector.connect(
        host='localhost',
        user='master',   #ALGUEM LEMBRA DE MUDAR ESSA MERDA PRA root. EU NO TO UBUNTU E TIVE QUE ESTUPRAR UMA MAIN PRA CONECTAR ESSA MERDA. ODEIO O UBUNTU     
        password='',         
        database='ashasha'
    )

def obter_tipos_deficiencia():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, tipo FROM tipo_deficiencia ORDER BY id")
    tipos = cursor.fetchall()
    cursor.close()
    conn.close()
    return tipos

def inserir_usuario(nome, idade, id_tipo):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO usuario (nome, idade, id_tipo_deficiencia) VALUES (%s, %s, %s)",
        (nome, idade, id_tipo)
    )
    conn.commit()
    cursor.close()
    conn.close()

def listar_usuarios():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT u.id, u.nome, u.idade, t.tipo
        FROM usuario u
        JOIN tipo_deficiencia t ON u.id_tipo_deficiencia = t.id
        ORDER BY u.id
    """)
    usuarios = cursor.fetchall()
    cursor.close()
    conn.close()
    return usuarios

def buscar_usuarios_por_deficiencia(id_tipo):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT u.id, u.nome, u.idade
        FROM usuario u
        WHERE u.id_tipo_deficiencia = %s
    """, (id_tipo,))
    usuarios = cursor.fetchall()
    cursor.close()
    conn.close()
    return usuarios