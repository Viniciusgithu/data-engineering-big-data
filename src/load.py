import sqlite3


class Load:
    def __init__(self):
        """Inicializa a classe de carga."""
        pass

    def create_sqlite_table(
        self, universities_list: list[dict], db_name: str, table_name: str
    ):
        """
        Método responsável por criar um banco SQLite e adicionar tabelas nele.

        Args:
            universities_list: list[dict]: Dados a serem inseridos.
            db_name: str: Nome do arquivo do banco de dados (sem .db).
            table_name: str: Nome da tabela a ser criada.
        """
        # Criar o banco e conectando-o
        con = sqlite3.connect(f"{db_name}.db")
        c = con.cursor()

        # Criação da tabela caso não exista
        c.execute(f"""
            CREATE TABLE IF NOT EXISTS {table_name}
                    (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    country TEXT,
                    state_province TEXT,
                    web_pages TEXT,
                    domains TEXT
                    );""")

        # Iteração e inserção dos dados
        for university in universities_list:
            c.execute(
                f"""INSERT INTO {table_name} (name, country, state_province, web_pages, domains) 
                         VALUES (?,?,?,?,?);""",
                (
                    university.get("name"),
                    university.get("country"),
                    university.get("state-province"),
                    ", ".join(university.get("web_pages", [])),
                    ", ".join(university.get("domains", [])),
                ),
            )

        con.commit()
        con.close()
