"""Camada de persistência em Excel (openpyxl) para o aplicativo financeiro."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any
from uuid import uuid4

from openpyxl import Workbook, load_workbook

ARQUIVO_PLANILHA = Path(__file__).resolve().parent / "financeiro.xlsx"

ABA_CATEGORIAS = "Categorias"
ABA_LANCAMENTOS = "Lancamentos"


def _normalizar_tipo(tipo: str) -> str:
    valor = (tipo or "").strip().lower()
    if valor in ("entrada", "entradas", "receita", "receitas"):
        return "Entrada"
    if valor in ("saída", "saida", "saídas", "saidas", "despesa", "despesas"):
        return "Saída"
    return "Saída"


def _parse_valor(valor: float | int | str) -> float:
    if isinstance(valor, (int, float)):
        numero = float(valor)
    else:
        texto = str(valor).strip().replace("R$", "").replace(" ", "")
        if "," in texto and "." in texto:
            texto = texto.replace(".", "").replace(",", ".")
        else:
            texto = texto.replace(",", ".")
        numero = float(texto)
    if numero <= 0:
        raise ValueError("O valor deve ser maior que zero.")
    return round(numero, 2)


def _parse_data(data_str: str) -> str:
    texto = (data_str or "").strip()
    if not texto:
        return datetime.now().strftime("%Y-%m-%d")
    for formato in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(texto, formato).strftime("%Y-%m-%d")
        except ValueError:
            continue
    raise ValueError("Use a data no formato AAAA-MM-DD ou DD/MM/AAAA.")


def formatar_data_br(data_iso: str) -> str:
    """Converte AAAA-MM-DD para DD/MM/AAAA na exibição."""
    texto = (data_iso or "").strip()
    try:
        return datetime.strptime(texto, "%Y-%m-%d").strftime("%d/%m/%Y")
    except ValueError:
        return texto


def inicializar_planilha(verbose: bool = False) -> Path:
    """Garante que o arquivo Excel e as abas obrigatórias existam."""
    if ARQUIVO_PLANILHA.exists():
        wb = load_workbook(ARQUIVO_PLANILHA)
    else:
        wb = Workbook()
        padrao = wb.active
        wb.remove(padrao)

    try:
        if ABA_CATEGORIAS not in wb.sheetnames:
            ws_cat = wb.create_sheet(ABA_CATEGORIAS)
            ws_cat.append(["Nome", "Tipo"])

        if ABA_LANCAMENTOS not in wb.sheetnames:
            ws_lan = wb.create_sheet(ABA_LANCAMENTOS)
            ws_lan.append(["ID", "Data", "Categoria", "Tipo", "Valor", "Descricao"])

        wb.save(ARQUIVO_PLANILHA)
    finally:
        wb.close()

    if verbose:
        print(f"Planilha pronta em: {ARQUIVO_PLANILHA}")
    return ARQUIVO_PLANILHA


def listar_categorias() -> list[tuple[str, str]]:
    """Retorna lista de (nome, tipo) ordenada por nome."""
    inicializar_planilha(verbose=False)
    wb = load_workbook(ARQUIVO_PLANILHA)
    try:
        ws = wb[ABA_CATEGORIAS]
        categorias: list[tuple[str, str]] = []
        for row in ws.iter_rows(min_row=2, values_only=True):
            nome = (row[0] or "").strip() if row and row[0] else ""
            if not nome:
                continue
            tipo = _normalizar_tipo(row[1] if len(row) > 1 and row[1] else "Saída")
            categorias.append((nome, tipo))
    finally:
        wb.close()

    categorias.sort(key=lambda item: item[0].lower())
    return categorias


def adicionar_categoria(nome: str, tipo: str) -> tuple[bool, str]:
    """Adiciona categoria se ainda não existir."""
    nome_limpo = (nome or "").strip()
    if not nome_limpo:
        return False, "Informe um nome para a categoria."

    tipo_norm = _normalizar_tipo(tipo)
    categorias_atuais = {n.lower() for n, _ in listar_categorias()}
    if nome_limpo.lower() in categorias_atuais:
        return False, f"A categoria '{nome_limpo}' já existe."

    wb = load_workbook(ARQUIVO_PLANILHA)
    try:
        ws = wb[ABA_CATEGORIAS]
        ws.append([nome_limpo, tipo_norm])
        wb.save(ARQUIVO_PLANILHA)
    finally:
        wb.close()
    return True, f"Categoria '{nome_limpo}' adicionada."


def remover_categoria(nome: str) -> tuple[bool, str]:
    """Remove categoria pelo nome (case-insensitive)."""
    alvo = (nome or "").strip().lower()
    if not alvo:
        return False, "Categoria inválida."

    inicializar_planilha(verbose=False)
    wb = load_workbook(ARQUIVO_PLANILHA)
    removido = False
    try:
        ws = wb[ABA_CATEGORIAS]
        for idx in range(ws.max_row, 1, -1):
            atual = (ws.cell(row=idx, column=1).value or "").strip().lower()
            if atual == alvo:
                ws.delete_rows(idx, 1)
                removido = True
        wb.save(ARQUIVO_PLANILHA)
    finally:
        wb.close()

    if removido:
        return True, f"Categoria '{nome}' removida."
    return False, "Categoria não encontrada."


def adicionar_lancamento(
    data: str,
    categoria: str,
    tipo: str,
    valor: float | int | str,
    descricao: str = "",
) -> tuple[bool, str]:
    """Valida e grava um lançamento com ID único na aba Lancamentos."""
    cat_limpa = (categoria or "").strip()
    if not cat_limpa:
        return False, "Selecione ou cadastre uma categoria antes de lançar."

    try:
        data_norm = _parse_data(data)
        valor_norm = _parse_valor(valor)
    except ValueError as exc:
        return False, str(exc)

    tipo_norm = _normalizar_tipo(tipo)
    desc_limpa = (descricao or "").strip()
    registro_id = uuid4().hex[:8]

    inicializar_planilha(verbose=False)
    wb = load_workbook(ARQUIVO_PLANILHA)
    try:
        ws = wb[ABA_LANCAMENTOS]
        ws.append([registro_id, data_norm, cat_limpa, tipo_norm, valor_norm, desc_limpa])
        wb.save(ARQUIVO_PLANILHA)
    finally:
        wb.close()
    return True, f"Lançamento salvo ({tipo_norm} de R$ {valor_norm:.2f})."


def listar_lancamentos(
    tipo_filtro: str | None = None,
    mes_filtro: str | None = None,
) -> list[dict[str, Any]]:
    """Retorna lançamentos com suporte a planilha com ou sem coluna ID."""
    inicializar_planilha(verbose=False)
    wb = load_workbook(ARQUIVO_PLANILHA)
    registros: list[dict[str, Any]] = []

    try:
        ws = wb[ABA_LANCAMENTOS]
        cabecalho = [str(c or "").strip().lower() for c in next(ws.iter_rows(min_row=1, max_row=1, values_only=True), [])]
        tem_id = bool(cabecalho and cabecalho[0] == "id")

        for linha_idx, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
            if not row or all(cell is None for cell in row):
                continue

            if tem_id:
                reg_id = str(row[0] or "").strip() or f"linha:{linha_idx}"
                data_val = str(row[1] or "").strip()
                cat_val = str(row[2] or "").strip()
                tipo_val = _normalizar_tipo(str(row[3] or "Saída"))
                raw_valor = row[4] if len(row) > 4 else 0.0
                desc_val = str(row[5] or "").strip() if len(row) > 5 else ""
            else:
                reg_id = f"linha:{linha_idx}"
                data_val = str(row[0] or "").strip()
                cat_val = str(row[1] or "").strip()
                tipo_val = _normalizar_tipo(str(row[2] or "Saída"))
                raw_valor = row[3] if len(row) > 3 else 0.0
                desc_val = str(row[4] or "").strip() if len(row) > 4 else ""

            try:
                valor_val = float(raw_valor or 0.0)
            except (TypeError, ValueError):
                valor_val = 0.0

            if tipo_filtro and tipo_filtro != "Todos" and tipo_val != tipo_filtro:
                continue
            if mes_filtro and mes_filtro != "Todos" and not data_val.startswith(mes_filtro):
                continue

            registros.append(
                {
                    "id": reg_id,
                    "linha": linha_idx,
                    "data": data_val,
                    "categoria": cat_val,
                    "tipo": tipo_val,
                    "valor": valor_val,
                    "descricao": desc_val,
                }
            )
    finally:
        wb.close()

    registros.sort(key=lambda r: (r["data"], r["linha"]), reverse=True)
    return registros


def remover_lancamento(identificador: str | int) -> tuple[bool, str]:
    """Remove lançamento pelo ID (ou fallback por linha se vier de planilha antiga)."""
    inicializar_planilha(verbose=False)
    wb = load_workbook(ARQUIVO_PLANILHA)
    removido = False

    try:
        ws = wb[ABA_LANCAMENTOS]
        cabecalho = [str(c or "").strip().lower() for c in next(ws.iter_rows(min_row=1, max_row=1, values_only=True), [])]
        tem_id = bool(cabecalho and cabecalho[0] == "id")

        alvo_str = str(identificador)
        if tem_id and not alvo_str.startswith("linha:"):
            for idx in range(ws.max_row, 1, -1):
                atual_id = str(ws.cell(row=idx, column=1).value or "").strip()
                if atual_id == alvo_str:
                    ws.delete_rows(idx, 1)
                    removido = True
                    break
        else:
            linha_excel = int(alvo_str.split(":", 1)[-1])
            if 2 <= linha_excel <= ws.max_row:
                ws.delete_rows(linha_excel, 1)
                removido = True

        wb.save(ARQUIVO_PLANILHA)
    finally:
        wb.close()

    if removido:
        return True, "Lançamento removido."
    return False, "Lançamento não encontrado."


def resumo_financeiro(lancamentos: list[dict[str, Any]]) -> dict[str, float]:
    """Calcula total de entradas, saídas e saldo a partir de uma lista de lançamentos."""
    entradas = sum(item["valor"] for item in lancamentos if item["tipo"] == "Entrada")
    saidas = sum(item["valor"] for item in lancamentos if item["tipo"] == "Saída")
    return {
        "entradas": round(entradas, 2),
        "saidas": round(saidas, 2),
        "saldo": round(entradas - saidas, 2),
    }