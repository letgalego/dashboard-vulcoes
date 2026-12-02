"""Leitura dos arquivos CSV do projeto.
"""

from pathlib import Path
import csv

# Pasta onde este arquivo .py está. Assim o programa encontra o CSV
# mesmo quando é executado a partir de outra pasta (como no Streamlit Cloud).
PASTA = Path(__file__).parent
CAMINHO_CSV = PASTA / "vulcoes.csv"
CAMINHO_CSV2 = PASTA / "tipos.csv"
CAMINHO_FAVORITOS = PASTA / "favoritos.csv"
CAMPOS_FAVORITO = ["nome", "tipo", "pais", "regiao", "altitude_m", "comentario"]


class Vulcao:
    """Representa um vulcão do catálogo."""

    def __init__(self, nome, tipo, ultima_erupcao, pais, regiao,
                 altitude_m, faixa_altitude, latitude, longitude):
        self.nome = nome
        self.tipo = tipo
        self.ultima_erupcao = ultima_erupcao
        self.pais = pais
        self.regiao = regiao
        self.altitude_m = altitude_m
        self.faixa_altitude = faixa_altitude
        self.latitude = latitude
        self.longitude = longitude

    @classmethod
    def de_dicionario(cls, dicionario):
        """Cria um Vulcao a partir de um registro (dicionário) do catálogo."""
        return cls(
            dicionario["nome"],
            dicionario["tipo"],
            dicionario["ultima_erupcao"],
            dicionario["pais"],
            dicionario["regiao"],
            dicionario["altitude_m"],
            dicionario["faixa_altitude"],
            dicionario["latitude"],
            dicionario["longitude"],
        )

    def erupcao_formatada(self):
        """Mostra o ano da última erupção. Ano negativo vira 'abs(ano) a.C.'."""
        if self.ultima_erupcao != "Desconhecido" and self.ultima_erupcao < 0:
            return f"{abs(self.ultima_erupcao)} a.C."
        return self.ultima_erupcao

    def altitude_formatada(self):
        """Mostra a altitude em metros, ou 'Sem dados' se não houver."""
        if self.altitude_m is None:
            return "Sem dados"
        return f"{self.altitude_m:.0f} m"

    def __str__(self):
        return (f"{self.nome} ({self.tipo}) - {self.pais}, "
                f"{self.altitude_formatada()}")


def converter_numero(valor):
    """Converte texto do CSV em número. Retorna None se estiver vazio ou inválido."""
    try:
        return float(valor)
    except (TypeError, ValueError):
        return None


def classificar_altitude(altitude):
    """Devolve a faixa de altitude de um vulcão."""
    if altitude is None:
        return "Sem dados"
    if altitude < 1000:
        return "Baixa (< 1000 m)"
    if altitude < 3000:
        return "Média (1000 a 2999 m)"
    return "Alta (≥ 3000 m)"


def converter_colunas(vulcoes):
    """Converte as colunas e cria a faixa de altitude."""
    for vulcao in vulcoes:
        vulcao["altitude_m"] = converter_numero(vulcao["altitude_m"])
        vulcao["latitude"] = converter_numero(vulcao["latitude"])
        vulcao["longitude"] = converter_numero(vulcao["longitude"])
        vulcao["faixa_altitude"] = classificar_altitude(vulcao["altitude_m"])
        vulcao["tipo"] = padronizar_tipo(vulcao["tipo"])
        vulcao["ultima_erupcao"] = padronizar_erupcao(vulcao["ultima_erupcao"])
    return vulcoes

def ler_arquivo():
    vulcoes = []
    with open(CAMINHO_CSV, "r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            vulcoes.append(linha)
    return converter_colunas(vulcoes)

def ler_tipos_de_vulcao():
    tipos = []
    with open(CAMINHO_CSV2, "r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")
        for linha in leitor:
            tipos.append(linha)
    return tipos

def quantidade_vulcoes_por_pais(vulcoes):
    """Retorna um dicionário com a quantidade de vulcões por país."""
    contagem = {}
    for vulcao in vulcoes:
        pais = vulcao["pais"]
        if pais in contagem:
            contagem[pais] += 1
        else:
            contagem[pais] = 1
    return contagem

def pais_com_mais_vulcoes(vulcoes):
    """Retorna o nome do país com maior quantidade de vulcões, e também, sua quantidade."""
    contagem = quantidade_vulcoes_por_pais(vulcoes)

    pais_mais_vulcoes = max(contagem, key=contagem.get) # pega o pais com a > quantidade de vulcoes, o max() compara 
                                                        # todos os valores da contagem e retorna a chave com o maior valor
    return pais_mais_vulcoes, contagem[pais_mais_vulcoes]

def padronizar_tipo(tipo):
    tipos = {
        "Stratovolcano(es)": "Stratovolcano",
        "Shield(s)": "Shield",
        "Caldera(s)": "Caldera",
        "Complex(es)": "Complex",
        "Lava cone(es)": "Lava cone",
        "Lava cone(s)": "Lava cone",
        "Lava dome(s)": "Lava dome",
        "Pyroclastic cone(s)": "Pyroclastic cone",
        "Tuff cone(s)": "Tuff cone",
        "Fissure vent(s)": "Fissure vent",
        "Maar(s)": "Maar",
    }
    if tipo in tipos:
        return tipos[tipo]

    return tipo

def padronizar_erupcao(erupcao):
    if erupcao == "Unknown":
        return "Desconhecido"

    return int(erupcao)

def vulcao_erupcao_mais_recente(vulcoes):
    vulcao_recente = None

    for vulcao in vulcoes:
        ano = vulcao["ultima_erupcao"]
        if ano != "Desconhecido":
            if vulcao_recente is None or ano > vulcao_recente["ultima_erupcao"]:
                vulcao_recente = vulcao

    return vulcao_recente

def top_tipos(vulcoes, quantidade=10):
    """Retorna os tipos de vulcão mais comuns, como lista de (tipo, quantidade)."""
    contagem = {}
    for vulcao in vulcoes:
        tipo = vulcao["tipo"]
        contagem[tipo] = contagem.get(tipo, 0) + 1

    ordenados = sorted(contagem.items(), key=lambda item: item[1], reverse=True)
    return ordenados[:quantidade]

def ordenar_vulcoes(vulcoes, campo, decrescente=False):
    """Ordena os registros de vulcões por um campo do dataset.

    Registros sem dado no campo (None ou "Desconhecido") não podem ser
    comparados com números, então ficam no fim da lista.
    """
    com_dado = [v for v in vulcoes if v[campo] not in (None, "Desconhecido")]
    sem_dado = [v for v in vulcoes if v[campo] in (None, "Desconhecido")]

    ordenados = sorted(
        com_dado,
        key=lambda v: v[campo].lower() if isinstance(v[campo], str) else v[campo],
        reverse=decrescente,
    )
    return ordenados + sem_dado

def salvar_favorito(vulcoes):
    """Acrescenta um vulcao no fim do arquivo de favoritos (modo "a")."""
    arquivo_ja_existia = CAMINHO_FAVORITOS.exists()
    with open(CAMINHO_FAVORITOS, "a", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS_FAVORITO)
        if not arquivo_ja_existia:
            escritor.writeheader()
        escritor.writerow({
            "nome": vulcoes["nome"],
            "tipo": vulcoes["tipo"],
            "pais": vulcoes["pais"],
            "regiao": vulcoes["regiao"],
            "altitude_m": vulcoes["altitude_m"],
            "comentario": "",
        })

def carregar_favoritos():
    """Lê os vulcões favoritos do arquivo CSV e devolve um dicionário: {titulo: dados do favorito}"""
    favoritos = {}
    try:
        with open(CAMINHO_FAVORITOS, encoding="utf-8", newline="") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                favoritos[linha["nome"]] = {
                    "tipo": linha["tipo"],
                    "pais": linha["pais"],
                    "regiao": linha["regiao"],
                    "altitude_m": linha["altitude_m"],
                    "comentario": linha.get("comentario", "")
                }
    except FileNotFoundError:
        pass  # Ainda não há favoritos: não é um erro
    return favoritos

def gravar_favoritos(favoritos):
    """Reescreve o arquivo inteiro com os favoritos do dicionário (modo "w")."""
    with open(CAMINHO_FAVORITOS, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS_FAVORITO)
        escritor.writeheader()
        for nome, info in favoritos.items():
            escritor.writerow({
                "nome": nome,
                "tipo": info["tipo"],
                "pais": info["pais"],
                "regiao": info["regiao"],
                "altitude_m": info["altitude_m"],
                "comentario": info["comentario"]
            })


if __name__ == "__main__":

    vulcoes = ler_arquivo()

    pais_mais_vulcoes, quantidade_maior_pais = pais_com_mais_vulcoes(vulcoes)

    print(pais_mais_vulcoes, quantidade_maior_pais)

    print(type(vulcoes[0]["ultima_erupcao"]))
    print(ler_tipos_de_vulcao())