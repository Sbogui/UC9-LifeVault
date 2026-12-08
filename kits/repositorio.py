"""Itens do banco como objetos do domínio (A05). Valores sempre por parâmetro, nunca colados no SQL."""
from kits.modelo import Kit


def inserir_item(con, kit_id, item):
    # item é um ItemKit da A05: ele já validou nome e quantidade.
    cur = con.cursor()
    cur.execute(
        "INSERT INTO item (kit_id, nome, quantidade) VALUES (%s, %s, %s)",
        (kit_id, item.nome, item.quantidade),
    )
    return cur.lastrowid  # o id que o AUTO_INCREMENT gerou


def _como_texto_comum(trecho):
    # No LIKE, % e _ são curingas; com a barra invertida na frente viram caracteres comuns.
    # A barra invertida vem primeiro, para não duplicar as que acabamos de colocar.
    return trecho.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def buscar_itens(con, kit_id, trecho):
    cur = con.cursor()
    cur.execute(
        "SELECT id, nome, quantidade FROM item WHERE kit_id = %s AND nome LIKE %s ORDER BY id",
        (kit_id, f"%{_como_texto_comum(trecho)}%"),
    )
    return cur.fetchall()  # lê tudo antes do próximo execute (evita "Unread result found")


def carregar_kit(con, kit_id):
    cur = con.cursor()
    cur.execute("SELECT nome FROM kit WHERE id = %s", (kit_id,))
    linhas = cur.fetchall()
    if not linhas:
        raise LookupError(f"kit {kit_id} não existe")
    kit = Kit(linhas[0][0])
    cur.execute("SELECT nome, quantidade FROM item WHERE kit_id = %s ORDER BY id", (kit_id,))
    for nome, quantidade in cur.fetchall():
        kit.adicionar(nome, quantidade)  # o Kit da A05 cria e valida o ItemKit
    return kit
