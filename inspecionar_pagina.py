from playwright.sync_api import sync_playwright
from datetime import datetime
from urllib.parse import urlparse, parse_qs
import re

CAMINHO_ARQUIVO = r"C:\AutomacaoTelemetria\violacoes.txt"

# Limpa o relatório anterior ao iniciar o programa

open(
    CAMINHO_ARQUIVO,
    "w",
    encoding="utf-8"
).close()

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False
    )

    context = browser.new_context(
        storage_state="transdata_login.json"
    )

    page = context.new_page()

    page.goto(
        "https://its00174.itstransdata.com/ITSReports"
    )

    print(
        "Transdata aberta."
    )

    while True:

        input(
            "\nAbra uma consulta e pressione ENTER..."
        )

        try:

            # -----------------------------
            # CAPTURA PREFIXO E DATA
            # -----------------------------

            url_consulta = page.evaluate("""
            () => {

                let urls = [];

                for (let i = 0; i < window.frames.length; i++) {

                    try {

                        urls.push(
                            window.frames[i].location.href
                        );

                    } catch(e) {}

                }

                return urls;

            }
            """)

            prefixo = "DESCONHECIDO"
            data_violacao = ""

            for url in url_consulta:

                if "/History/Map" in url:

                    parametros = parse_qs(
                        urlparse(url).query
                    )

                    prefixo = (
                        parametros
                        .get(
                            "prefixo",
                            ["DESCONHECIDO"]
                        )[0]
                    )

                    data_violacao = (
                        parametros
                        .get(
                            "dataIni",
                            [""]
                        )[0]
                    )

                    break

            # -----------------------------
            # CAPTURA EVENTOS
            # -----------------------------

            eventos = page.evaluate("""
            () => {

                return Array.from(
                    window.frames[0]
                    .document
                    .querySelectorAll(
                        "li.type01"
                    )
                ).map(x => ({

                    assunto:
                        x.querySelector(
                            "a.assunto"
                        )?.innerText,

                    descricao:
                        x.querySelector(
                            "span.descricao"
                        )?.innerText,

                    dtIni:
                        x.querySelector(
                            "input[name='dtIni']"
                        )?.value

                }));

            }
            """)

            print(
                "\nQuantidade de eventos:",
                len(eventos)
            )

            violacoes = []

            cabecalho_gravado = False

            for evento in eventos:

                assunto = str(
                    evento["assunto"]
                )

                if assunto.startswith(
                    "Fim"
                ):
                    continue

                numeros = re.findall(
                    r"\d+",
                    str(evento["descricao"])
                )

                if not numeros:
                    continue

                velocidade = int(
                    numeros[-1]
                )

                # Ignora áreas especiais
                if velocidade <= 60:
                    continue

                timestamp = int(
                    evento["dtIni"]
                )

                horario = datetime.fromtimestamp(
                    timestamp / 1000
                )

                if not cabecalho_gravado:

                    violacoes.append(
                        f"{prefixo} {data_violacao[:5]}"
                    )

                    violacoes.append(
                        "Excedeu:"
                    )

                    cabecalho_gravado = True

                violacoes.append(
                    f"{horario.strftime('%H:%M')} {velocidade}"
                )

            print(
                "\nVIOLAÇÕES ENCONTRADAS:\n"
            )

            if violacoes:

                for linha in violacoes:

                    print(linha)

            else:

                print(
                    "Nenhuma violação encontrada."
                )

            with open(
                CAMINHO_ARQUIVO,
                "a",
                encoding="utf-8"
            ) as arquivo:

                if violacoes:

                    for linha in violacoes:

                        arquivo.write(
                            linha + "\n"
                        )

                    arquivo.write(
                        "\n\n"
                    )

            print(
                f"\nArquivo atualizado:"
            )

            print(
                CAMINHO_ARQUIVO
            )

        except Exception as erro:

            print(
                "\nErro durante a extração:"
            )

            print(erro)

        print(
            "\n======================"
        )

        print(
            "1 - Encerrar script"
        )

        print(
            "2 - Nova consulta"
        )

        print(
            "======================"
        )

        opcao = input(
            "Escolha: "
        )

        if opcao == "1":

            break

    browser.close()
