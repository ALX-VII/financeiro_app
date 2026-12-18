# Criar e carregar arquivos .xlsx com openpyxl.Workbook() e load_workbook() .

from openpyxl import load_workbook

caminho_planilha = '/home/alexnunesjardim/Documentos/GitHub/Projetos/financeiro_app/dia1/planilhas/Alunos.xlsx'

arquivo = load_workbook(caminho_planilha)

#ver as abas
print(arquivo.sheetnames)

#pegar a aba ativa
aba_atual = arquivo.active
print(aba_atual)

#selecionar uma aba específica
aba_alunos = arquivo['Planilha1']
print(aba_alunos)

#selecionar células
valor_a1 =aba_alunos['A1'].value
valor_b1 = aba_alunos.cell(column=2 , row=1).value

print(f' A1 = {valor_a1}')
print(f' B1 = {valor_b1}')

#edição
aba_alunos.cell(column=2 , row=1).value = 'Prova 1'

arquivo.save(caminho_planilha)


#ultima linha
print(f'linha: = {aba_alunos.max_row } linha: {len(aba_alunos['A'])}')

#ultima coluna
print(f'coluna: = {aba_alunos.max_column} linha: {len(aba_alunos['1'])}')

