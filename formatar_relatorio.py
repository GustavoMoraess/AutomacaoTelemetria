import re

CAMINHO_ENTRADA = r"C:\AutomacaoTelemetria\violacoes.txt"
CAMINHO_SAIDA = r"C:\AutomacaoTelemetria\email_formatado.txt"

# Limpa arquivo anterior
open(
    CAMINHO_SAIDA,
    "w",
    encoding="utf-8"
).close()

with open(
    CAMINHO_ENTRADA,
    "r",
    encoding="utf-8"
) as arquivo:

    linhas = [
        linha.strip()
        for linha in arquivo.readlines()
    ]

# -----------------------------------------
# DICIONÁRIO:
# chave = (prefixo, data)
# valor = lista de violações
# -----------------------------------------

veiculos = {}

i = 0

while i < len(linhas):

    linha = linhas[i]

    if not linha:

        i += 1
        continue

    if re.match(
        r"^\d+\s+\d{2}/\d{2}$",
        linha
    ):

        partes = linha.split()

        prefixo = partes[0]
        data = partes[1]

        chave = (
            prefixo,
            data
        )

        if chave not in veiculos:

            veiculos[chave] = []

        i += 1

        while i < len(linhas):

            linha_atual = linhas[i]

            if not linha_atual:

                i += 1
                continue

            if re.match(
                r"^\d+\s+\d{2}/\d{2}$",
                linha_atual
            ):
                break

            if linha_atual == "Excedeu:":

                i += 1
                continue

            if re.match(
                r"^\d{2}:\d{2}\s+\d+$",
                linha_atual
            ):

                horario, velocidade = (
                    linha_atual.split()
                )

                registro = (
                    horario,
                    velocidade
                )

                if registro not in veiculos[chave]:

                    veiculos[chave].append(
                        registro
                    )

            i += 1

        continue

    i += 1

# -----------------------------------------
# GERA SAÍDA FORMATADA
# -----------------------------------------

saida = []

for (prefixo, data), eventos in sorted(
    veiculos.items()
):

    saida.append(
        f"Prefixo: {prefixo}"
    )

    saida.append(
        f"Data: {data}/2026"
    )

    saida.append(
        "Obs: Excedeu limite de velocidade nos seguintes horários:"
    )

    eventos.sort()

    for horario, velocidade in eventos:

        saida.append(
            f"{horario} - {velocidade} Km/h"
        )

    saida.append("")
    saida.append("")

with open(
    CAMINHO_SAIDA,
    "w",
    encoding="utf-8"
) as arquivo:

    arquivo.write(
        "\n".join(saida)
    )

print(
    f"Relatório formatado criado em:\n{CAMINHO_SAIDA}"
)
