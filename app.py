import requests
from bs4 import BeautifulSoup

url = "https://redeglobo.globo.com/rj/tvriosul/programacao/"
res = requests.get(url)
res.raise_for_status()

soup = BeautifulSoup(res.text, "html.parser")

# Lista de todos os itens de data
datas = soup.select("ul.date-selector-v2__dates li")

# Encontrar índice do item com "selected today"
indice_hoje = None
for i, li in enumerate(datas):
    if li.select_one(".selected.today"):
        indice_hoje = i
        break

if indice_hoje is not None:
    proximos = []
    for li in datas[indice_hoje + 1:indice_hoje + 3]:
        botao = li.find("button")
        if botao and botao.has_attr("aria-label"):
            # Extrai o texto do aria-label
            texto = botao["aria-label"]
            # Pega apenas o dia e o mês (ex.: "15 de Agosto")
            partes = texto.split(" ")
            for idx, parte in enumerate(partes):
                if parte.isdigit():
                    dia = parte
                    mes = partes[idx + 2]  # pula o "de"
                    proximos.append(f"{dia}/{mes}")
                    break

    print("Próximos dois dias encontrados:", proximos)
else:
    print("Dia de hoje não encontrado na tabela.")
