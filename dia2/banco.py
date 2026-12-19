from pathlib import Path

from openpyxl import Workbook, load_workbook

pasta_destino = Path(
    "/home/alexnunesjardim/Documentos/GitHub/Projetos/financeiro_app/dia1/planilhas/financeiro.xlsx"
)


def inicializar_planilha(caminho_arquivo: Path):
    caminho_arquivo.parent.mkdir(parents=True, exist_ok=True)

    if caminho_arquivo.exists():
        wb = load_workbook(caminho_arquivo)
        print("Abrindo Planilha...")
    else:
        wb = Workbook()
        print("Criando Planilha...")

    gerar_abas(wb)
    wb.save(caminho_arquivo)
    print(f"Arquivo salvo com sucesso em: {caminho_arquivo.resolve()}")


def gerar_abas(wb):
    # 1. Configura a aba "Lançamentos"
    if "Lançamentos" not in wb.sheetnames:
        aba_lancamentos = wb.active
        aba_lancamentos.title = "Lançamentos"
        aba_lancamentos.append(["Data", "Categoria", "Tipo", "Valor"])
    else:
        aba_lancamentos = wb["Lançamentos"]

    # 2. Configura a aba "Categorias"
    if "Categorias" not in wb.sheetnames:
        aba_categorias = wb.create_sheet(title="Categorias")
        aba_categorias.append(["Nome", "Tipo"])
    else:
        aba_categorias = wb["Categorias"]
    # retorno pra usá-las em outras funções para inserir dados.
    return aba_lancamentos, aba_categorias


inicializar_planilha(pasta_destino)
