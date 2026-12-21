from pathlib import Path

from openpyxl import Workbook, load_workbook

PASTA_DESTINO = Path(
    "/home/alexnunesjardim/Documentos/GitHub/Projetos/financeiro_app/dia1/planilhas/financeiro.xlsx"
)

CABECALHO_LANCAMENTOS = ["Data", "Categoria", "Tipo", "Valor"]
CABECALHO_CATEGORIAS = ["Nome", "Tipo"]


def _garantir_cabecalho(aba, cabecalho: list[str]) -> None:
    """Escreve o cabeçalho na linha 1 apenas se ela estiver vazia."""
    primeira_linha = [
        aba.cell(row=1, column=i).value for i in range(1, len(cabecalho) + 1)
    ]
    if all(valor is None for valor in primeira_linha):
        for col, texto in enumerate(cabecalho, start=1):
            aba.cell(row=1, column=col, value=texto)


def gerar_abas(wb):
    if "Lancamentos" not in wb.sheetnames:
        aba_lancamentos = wb.active
        aba_lancamentos.title = "Lancamentos"
    else:
        aba_lancamentos = wb["Lancamentos"]
    _garantir_cabecalho(aba_lancamentos, CABECALHO_LANCAMENTOS)

    if "Categorias" not in wb.sheetnames:
        aba_categorias = wb.create_sheet(title="Categorias")
    else:
        aba_categorias = wb["Categorias"]
    _garantir_cabecalho(aba_categorias, CABECALHO_CATEGORIAS)

    return aba_lancamentos, aba_categorias


def inicializar_planilha(
    caminho_arquivo: Path = PASTA_DESTINO, verbose: bool = True
) -> Path:
    caminho_arquivo.parent.mkdir(parents=True, exist_ok=True)

    if caminho_arquivo.exists():
        wb = load_workbook(caminho_arquivo)
        if verbose:
            print("Abrindo planilha existente...")
    else:
        wb = Workbook()
        if verbose:
            print("Criando nova planilha...")

    gerar_abas(wb)
    wb.save(caminho_arquivo)
    wb.close()
    if verbose:
        print(f"Arquivo salvo em: {caminho_arquivo.resolve()}")
    return caminho_arquivo


def carregar_aba(caminho_arquivo: Path, nome_aba: str):
    if not caminho_arquivo.exists():
        inicializar_planilha(caminho_arquivo, verbose=False)
    wb = load_workbook(caminho_arquivo)
    return wb, wb[nome_aba]


def listar_categorias(caminho_arquivo: Path = PASTA_DESTINO) -> list[tuple[str, str]]:
    wb, aba = carregar_aba(caminho_arquivo, "Categorias")
    try:
        categorias = []
        for nome, tipo in aba.iter_rows(min_row=2, values_only=True):
            if nome:
                categorias.append(
                    (str(nome).strip(), str(tipo).strip() if tipo else "")
                )
        return categorias
    finally:
        wb.close()


def adicionar_categoria(
    nome: str, tipo: str, caminho_arquivo: Path = PASTA_DESTINO
) -> bool:
    nome_limpo = nome.strip()
    tipo_limpo = tipo.strip()
    if not nome_limpo:
        return False

    wb, aba = carregar_aba(caminho_arquivo, "Categorias")
    try:
        existentes = {
            str(linha[0]).strip().lower()
            for linha in aba.iter_rows(min_row=2, values_only=True)
            if linha and linha[0]
        }
        if nome_limpo.lower() in existentes:
            return False

        aba.append([nome_limpo, tipo_limpo])
        wb.save(caminho_arquivo)
        return True
    finally:
        wb.close()


def remover_categoria(nome: str, caminho_arquivo: Path = PASTA_DESTINO) -> bool:
    alvo = nome.strip().lower()
    if not alvo:
        return False

    wb, aba = carregar_aba(caminho_arquivo, "Categorias")
    try:
        for indice, linha in enumerate(
            aba.iter_rows(min_row=2, values_only=True), start=2
        ):
            atual = str(linha[0]).strip().lower() if linha and linha[0] else ""
            if atual == alvo:
                aba.delete_rows(indice, amount=1)
                wb.save(caminho_arquivo)
                return True
        return False
    finally:
        wb.close()


if __name__ == "__main__":
    inicializar_planilha()
    adicionar_categoria("Salário", "Entrada")
    adicionar_categoria("Mercado", "Saída")
    adicionar_categoria("Lazer", "Saída")
    remover_categoria("Lazer")
    print("Categorias atuais:", listar_categorias())
