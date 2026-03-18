from src import Extract, Load

if __name__ == "__main__":
    extractor = Extract()
    loader = Load()
    paises = ["Brazil"]

    for pais in paises:
        print(f"Processando dados de: {pais}")
        dados = extractor.extract_country(pais)

        if dados is None:
            print(f"  Pulando {pais} (falha na extração)")
            continue

        nome_tabela = f"universidades_{pais.lower()[:2]}"
        loader.create_sqlite_table(dados, "universities", nome_tabela)

    print("ETL concluído com sucesso!")
