# Automação de Telemetria

Aplicação simples em Python para automação de consulta de discos de tacógrafo.
O aplicativo lê históricos de veículos de transporte público por meio de discos de tacógrafo no portal ITSReports da Transdata e retorna se houveram violações de velocidade acima de 60 Km/h. Caso positivo, a aplicação lista quais foram essas ocorrências, seu respectivo horário e grava essas informações em um arquivo txt presente na mesma pasta, chamado de "Violacoes".

Como esta foi uma ferramenta desenvolvida no intuito de facilitar e automatizar meu trabalho, tem um outro arquivo python dentro deste mesmo projeto intitulado de "formatar_relatorio" que formata as velocidades excedidas para serem inseridas no formato de um e-mail que é enviado com as velocidades para o setor responsável diariamente.
