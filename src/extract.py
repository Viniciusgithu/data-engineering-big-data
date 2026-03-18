import time

import requests


class Extract:
    def __init__(self):
        """Inicializa a classe de extração."""
        self.max_retries = 3

    def extract_country(self, country: str) -> list[dict]:
        """
        Método responsável por acessar a url e transformar o json em uma lista de dicionários.

        Args:
            country: str: Nome do país para busca na API.

        Returns:
            list[dict]: Lista de dicionários contendo os dados das universidades.
        """
        url = f"http://universities.hipolabs.com/search?country={country}"

        for attempt in range(1, self.max_retries + 1):
            try:
                response = requests.get(url, timeout=60)
                response.raise_for_status()
                return response.json()
            except Exception as e:
                if attempt < self.max_retries:
                    wait = attempt * 2
                    print(f"  Tentativa {attempt} falhou, tentando novamente em {wait}s...")
                    time.sleep(wait)
                else:
                    print(f"  Erro: Falha ao buscar dados de {country} após {self.max_retries} tentativas: {e}")
                    return None
