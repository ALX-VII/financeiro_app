#Verificar existência de arquivos usando os.path.exists() .

import os

caminho1 = '/home/alexnunesjardim/Documentos/GitHub/Projetos/financeiro_app/dia1/planilhas/Alunos.xlsx'
caminho2 = "/home/alexnunesjardim/Documentos/GitHub/Projetos/financeiro_app/dia1/planilhas/a"


def verificar_caminho(caminho):
    if os.path.exists(caminho):
        print("Caminho encontrado.")
    else:
        print("Caminho não existe.")



verificar_caminho(caminho1)
verificar_caminho(caminho2)

