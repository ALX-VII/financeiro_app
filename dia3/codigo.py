# Iter rows e Iter cols

from openpyxl import load_workbook

caminho_planilha = "/home/alexnunesjardim/Documentos/GitHub/Projetos/financeiro_app/dia1/planilhas/Alunos.xlsx"

wb = load_workbook(caminho_planilha)

wb = wb["Planilha1"]


# for linha in wb.iter_rows():
#     print()
#     for celula in linha:
#         print(celula.value)

print("-" * 30)

for linha in wb.iter_rows(min_row=1, min_col=1, max_col=5, max_row=1):
    for celula in linha:
        print(f"linha: {celula.value}   ")


# for coluna in wb.iter_cols():
#     print()
#     for celula in coluna:
#         print(celula.value)

for coluna in wb.iter_cols(min_row=1, min_col=1, max_col=1, max_row=5):
    for celula in coluna:
        print(celula.value)
