import sys
import pandas as pd
import requests
from bs4 import BeautifulSoup


class GeScraper:
    BASE_URL = "https://ge.globo.com/futebol"

    def __init__(self, time: str):
        self.time = time.strip().lower().replace(" ", "-")

        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "Anvil/1.0 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            )
        }

    def _get_soup(self, url: str) -> BeautifulSoup:
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.text, "html.parser")
        except requests.exceptions.RequestException as e:
            print(f"\n[Erro] Falha ao conectar com o servidor: {e}")
            sys.exit(1)

    def obter_noticias(self) -> list:
        url = f"{self.BASE_URL}/times/{self.time}/"
        soup = self._get_soup(url)

        noticias = soup.find_all("a", class_="feed-post-link")
        return [noticia.text.strip() for noticia in noticias[:5]]

    def obter_tabela_brasileirao(self) -> pd.DataFrame:
        url = f"{self.BASE_URL}/brasileirao-serie-a/"
        soup = self._get_soup(url)

        elementos_tabela = soup.find_all("strong", class_="classificacao__equipe--nome")
        if not elementos_tabela:
            elementos_tabela = soup.find_all("span", class_="ranking-item__name")

        times = [t.text.strip() for t in elementos_tabela]
    
        df = pd.DataFrame(times, columns=["Time"])
        df.index = df.index + 1
        df.index.name = "Posição"
        return df

    def obter_proximos_jogos(self) -> list:
        url = f"{self.BASE_URL}/times/{self.time}/"
        soup = self._get_soup(url)
        jogos = soup.find_all("div", class_="jogo-metadata")
        if not jogos:
            jogos = soup.find_all("div", class_="lista-jogos__jogo")

        return [jogo.text.strip().replace("\n", " ") for jogo in jogos[:5]]


class InterfaceUsuario:
    @staticmethod
    def exibir_menu():
        print("\n" + "=" * 30)
        print("      PORTAL DE FUTEBOL      ")
        print("=" * 30)
        print("1 - Últimas Notícias")
        print("2 - Tabela do Brasileirão (Série A)")
        print("3 - Próximos Jogos")
        print("0 - Sair")
        print("=" * 30)

    def executar(self):
        time_escolhido = input("Digite o nome do seu time: ")
        scraper = GeScraper(time_escolhido)

        while True:
            self.exibir_menu()
            escolha = input("Digite a sua opção: ").strip()

            if escolha == "1":
                print(f"\n--- Últimas Notícias do {time_escolhido.title()} ---")
                noticias = scraper.obter_noticias()
                with open("noticias.txt", "w", encoding="utf-8") as arquivo:
                    for noticia in noticias:
                        arquivo.write(noticia + "\n")
                print("\nNotícias salvas em noticias.txt")
                if noticias:
                    for n in noticias:
                        print(f"👉 {n}")
                else:
                    print("Nenhuma notícia encontrada no momento.")

            elif escolha == "2":
                print("\n--- Tabela de Classificação Série A ---")
                tabela = scraper.obter_tabela_brasileirao()
                if not tabela.empty:
                    print(tabela.to_string())
                    tabela.to_csv("tabela_brasileirao.csv", index=True)
                    print("\nTabela salva em tabela_brasileirao.csv")
                else:
                    print("Não foi possível carregar a tabela.")

            elif escolha == "3":
                print(f"\n--- Próximos Jogos do {time_escolhido.title()} ---")
                jogos = scraper.obter_proximos_jogos()
                if jogos:
                    for j in jogos:
                        print(f"📅 {j}")
                else:
                    print("Nenhum jogo agendado encontrado.")

            elif escolha == "0":
                print("\nEncerrando o programa. Até mais!")
                break
            else:
                print("\nOpção inválida! Tente novamente.")


if __name__ == "__main__":
    app = InterfaceUsuario()
    app.executar()
