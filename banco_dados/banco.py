import sqlite3
import os

def criar_tabela():
    caminho_db = os.path.join(os.path.dirname(__file__), "produtos.db")
    conn = sqlite3.connect(caminho_db)

    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL,
            quantidade INTEGER NOT NULL,
            total REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def salvar_produto_sqlite(produto):
    caminho_db = os.path.join(os.path.dirname(__file__), "produtos.db")
    conn = sqlite3.connect(caminho_db)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO produtos (nome, preco, quantidade, total)
        VALUES (?, ?, ?, ?)
    """, (produto['produto'], produto['preco'], produto['qnt_estoque'], produto['vlt_total_estoque']))
    conn.commit()
    conn.close()


def buscar_produtos_com_id():
    caminho_db = os.path.join(os.path.dirname(__file__), "produtos.db")
    conn = sqlite3.connect(caminho_db)
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, preco, quantidade, total FROM produtos")
    resultados = cursor.fetchall()
    conn.close()

    lista = []
    for linha in resultados:
        lista.append({
            "id": linha[0],
            "produto": linha[1],
            "preco": linha[2],
            "qnt_estoque": linha[3],
            "vlt_total_estoque": linha[4]
        })
    return lista


def excluir_produto_sqlite(id_produto):
    caminho_db = os.path.join(os.path.dirname(__file__), "produtos.db")
    conn = sqlite3.connect(caminho_db)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM produtos WHERE id = ?", (id_produto,))
    conn.commit()
    conn.close()
