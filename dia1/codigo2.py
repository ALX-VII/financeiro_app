#Criar abas com wb.create_sheet() e adicionar linhas com append() .

from pathlib import Path
import openpyxl

# 1. Define o caminho da pasta desejada
# Você pode usar caminho relativo (ex: "dados/planilhas")
# ou absoluto (ex: Path.home() / "Documentos/GitHub/Projetos/financeiro_app/dados")
pasta_destino = Path("/home/alexnunesjardim/Documentos/GitHub/Projetos/financeiro_app/dia1/planilhas/")

# 2. Cria a pasta se ela não existir
# parents=True: cria subpastas intermediárias se necessário
# exist_ok=True: não dá erro se a pasta já existir
pasta_destino.mkdir(parents=True, exist_ok=True)

# 3. Monta o caminho completo unindo a pasta e o nome do arquivo
caminho_arquivo = pasta_destino / "controle_financeiro.xlsx"

# --- Criação da planilha ---
wb = openpyxl.Workbook()
aba_gastos = wb.active
aba_gastos.title = "Gastos"

aba_receitas = wb.create_sheet(title="Receitas")

aba_gastos.append(["Data", "Descrição", "Categoria", "Valor"])
aba_gastos.append(["18/12/2026", "Supermercado", "Alimentação", 250.50])

aba_receitas.append(["Data", "Fonte", "Valor"])
aba_receitas.append(["18/12/2026", "Salário", 3500.00])

# 4. Salva passando o caminho completo
wb.save(caminho_arquivo)
print(f"Arquivo salvo com sucesso em: {caminho_arquivo.resolve()}")
