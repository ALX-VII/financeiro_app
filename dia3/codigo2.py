# excluir linha

import openpyxl

caminho_planilha = "/home/alexnunesjardim/Documentos/GitHub/Projetos/financeiro_app/dia1/planilhas/Bairros2.xlsx"
wb = openpyxl.load_workbook(caminho_planilha)
aba = wb["Base de Dados"]


aba.delete_rows(2)

wb.save(caminho_planilha)
