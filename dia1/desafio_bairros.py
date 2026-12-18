

from openpyxl import load_workbook
from copy import copy


def criar_aba(bairro,arquivo_base,estilos_cabecalho):
    print(f'\nCriando Aba: {bairro}')
    if bairro not in arquivo_base.sheetnames:
        arquivo_bairros.create_sheet(bairro)
        nova_aba = arquivo_base[bairro]
        nova_aba['A1'].value = "Data de Nascimento"
        nova_aba['B1'].value = "Pessoa"
        nova_aba['C1'].value = "Bairro"
        nova_aba['A1']._style = estilos_cabecalho
        nova_aba['B1']._style = estilos_cabecalho
        nova_aba['C1']._style = estilos_cabecalho
        
        

    
def tranferir_informacoes_aba(aba_origem,aba_destino,linha_origem):
  
   linha_destino = aba_destino.max_row +1
   for coluna in range(1,4):
       celula_origem = aba_origem.cell(row=linha_origem,column=coluna)
       celula_destino = aba_destino.cell(row=linha_destino,column=coluna)
       celula_destino.value = celula_origem.value
       celula_destino._style = copy(celula_origem._style)
       print(f'Tranferindo informações: {celula_origem.value}')
       

caminho_planilha = '/home/alexnunesjardim/Documentos/GitHub/Projetos/financeiro_app/dia1/planilhas/Bairros.xlsx'
caminho_planilha2 = '/home/alexnunesjardim/Documentos/GitHub/Projetos/financeiro_app/dia1/planilhas/Bairros2.xlsx'



arquivo_bairros = load_workbook(caminho_planilha)
aba_basedados = arquivo_bairros['Base de Dados']
ultima_linha = aba_basedados.max_row
estilos_cabecalho = copy(aba_basedados['A1']._style)

for linha in range(2,ultima_linha+1):
    bairro  = aba_basedados.cell(row=linha, column=3).value
    #bairro  = aba_basedados.cell(f'C{linha}').value
    if not bairro: #linhas vazias finaliza o loop
        break
    #criar aba
    criar_aba(bairro,arquivo_bairros,estilos_cabecalho)

    #tranferir as informações
    aba_destino = arquivo_bairros[bairro]
    tranferir_informacoes_aba(aba_basedados,aba_destino,linha)


arquivo_bairros.save(caminho_planilha2)