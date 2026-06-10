import re

CAMINHO_ENTRADA = r"C:\AutomacaoTelemetria\violacoes.txt"
CAMINHO_SAIDA = r"C:\AutomacaoTelemetria\email_formatado.txt"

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

saida = []

i = 0

while i < len(linhas):

    linha = linhas[i]

    if not linha:

        i += 1
        continue

    # Cabeçalho:
    # 23402 03/06

    if re.match(
        r"^\d+\s+\d{2}/\d{2}$",
        linha
    ):

        partes = linha.split()

        prefixo = partes[0]

        data = partes[1]

        saida.append(
            f"Prefixo: {prefixo}"
        )

        saida.append(
            f"Data: {data}/2026"
        )

        saida.append(
            "Obs: Excedeu limite de velocidade nos seguintes horários:"
        )

        i += 1

        while i < len(linhas):

            linha_atual = linhas[i]

            if not linha_atual:

                i += 1
                continue

            # Encontrou próximo veículo
            if re.match(
                r"^\d+\s+\d{2}/\d{2}$",
                linha_atual
            ):
                break

            # Ignora linha "Excedeu:"
            if linha_atual == "Excedeu:":

                i += 1
                continue

            # Horário + velocidade
            if re.match(
                r"^\d{2}:\d{2}\s+\d+$",
                linha_atual
            ):

                horario, velocidade = (
                    linha_atual.split()
                )

                saida.append(
                    f"{horario} - {velocidade} Km/h"
                )

            i += 1

        saida.append("")
        saida.append("")

        continue

    i += 1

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
