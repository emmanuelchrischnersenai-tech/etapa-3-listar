

import mysql.connector
from mysql.connector import Error


def conectar():
    try:
        conexao = mysql.connector.connect(
            host="localhost",       # Endereço
            user="root",            # Usuário
            password="senai",       # Senha
            database="estodolist"   # Database criado
        )

        cursor = conexao.cursor(dictionary=True)

        # Retorna duas informações: conexão e cursor
        return conexao, cursor

    except Error as erro:
        print(f"ERRO! Falha ao se conectar com o banco de dados: {erro}")
        return None, None


# ---- Função Inserir tarefa
def inserir_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade):
    conexao, cursor = conectar()

    if conexao is None:
        return False

    try:
        sql = """
            INSERT INTO tarefa
            (nomeTarefa, descricao, categoria, data_prazo, prioridade)
            VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(sql, (
            nome_tarefa,
            descricao,
            categoria,
            data_prazo,
            prioridade
        ))

        conexao.commit()
        return True

    except Error as erro:
        print(f"ERRO! Falha ao inserir a tarefa: {erro}")
        return False

    finally:
        cursor.close()
        conexao.close()


# ------------------------------------------------------------
# Retorna todas as tarefas cadastradas no Banco de Dados
def consultar_tarefas():

    conexao, cursor = conectar()

    if conexao is None:
        return []

    try:
        sql = """
            SELECT
                idtarefa,
                nomeTarefa,
                descricao,
                categoria,
                dataPrazo,
                prioridade,
                status
            FROM tarefa
        """

        cursor.execute(sql)
        tarefas = cursor.fetchall()

        return tarefas

    except Error as erro:
        print(f"ERRO! Falha ao listar as tarefas: {erro}")
        return []

    finally:
        cursor.close()
        conexao.close()


# ------------------------------------------------------------
# Essa função marca como Concluída a tarefa indicada
def concluir_tarefa(idtarefa):

    conexao, cursor = conectar()

    if conexao is None:
        return False

    try:
        sql = "UPDATE tarefa SET status = 'Concluída' WHERE idtarefa = %s"

        cursor.execute(sql, (idtarefa,))
        conexao.commit()

        return True

    except Error as erro:
        print(f"ERRO! Falha ao concluir a tarefa: {erro}")
        return False

    finally:
        cursor.close()
        conexao.close()

def reabrir_tarefa(idtarefa):

    conexao, cursor = conectar()

    if conexao is None:
        return False

    try:
        sql = "UPDATE tarefa SET status = 'Pendente' WHERE idtarefa = %s"

        cursor.execute(sql, (idtarefa,))
        conexao.commit()

        return True

    except Error as erro:
        print(f"ERRO! Falha ao concluir a tarefa: {erro}")
        return False

    finally:
        cursor.close()
        conexao.close()


# ------------------------------------------------------------
# Essa função irá editar as informações da tarefa
def alterar_tarefa(idtarefa, nome_tarefa, descricao, categoria, data_prazo, prioridade):

    conexao, cursor = conectar()

    if conexao is None:
        return False

    try:
        sql = """
            UPDATE tarefa
            SET
                nomeTarefa = %s,
                descricao = %s,
                categoria = %s,
                dataPrazo = %s,
                prioridade = %s
            WHERE idtarefa = %s
        """

        cursor.execute(sql, (
            nome_tarefa,
            descricao,
            categoria,
            data_prazo,
            prioridade,
            idtarefa
        ))

        conexao.commit()
        print("comitou")
        return True

    except Error as erro:
        print(f"ERRO! Falha ao editar a tarefa: {erro}")
        return False

    finally:
        cursor.close()
        conexao.close()


# ------------------------------------------------------
# APAGAR TAREFA
def apagar_tarefa(idtarefa):

    conexao, cursor = conectar()

    if conexao is None:
        return False

    try:
        sql = "DELETE FROM tarefa WHERE idtarefa = %s"

        cursor.execute(sql, (idtarefa,))
        conexao.commit()

        return True

    except Error as erro:
        print(f"ERRO! Falha ao excluir a tarefa: {erro}")
        return False

    finally:
        cursor.close()
        conexao.close()

def buscar_tarefa(idtarefa):
    conexao,cursor = conectar()
    if conexao is None:
        return None
    try:
        sql= """
            SELECT idTarefa AS idTarefa, dataPrazo AS data_prazo,
              nomeTarefa AS nome_tarefa, status, descricao,
                categoria, prioridade
            FROM tarefa WHERE idTarefa = %s
            """
        cursor.execute(sql, (idtarefa,))
        return cursor.fetchone() #Im dicionário, ou nome se não existir
    except Error as erro:
        print(f"ERRO! Falha ao buscar a tarefa: {erro}")
        return None
    finally:
        cursor.close()
        conexao.close()

