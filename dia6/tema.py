from typing import Any

CORES = {
    "fundo_janela": ("#eef2f6", "#11151c"),
    "fundo_sidebar": ("#e3e8ef", "#161b24"),
    "fundo_card": ("#ffffff", "#1b222e"),
    "fundo_card_destaque": ("#f8fafc", "#222b3a"),
    "borda_suave": ("#cbd5e1", "#2e394b"),
    "texto_principal": ("#0f172a", "#e6edf3"),
    "texto_secundario": ("#475569", "#94a3b8"),
    "entrada": ("#15803d", "#22c55e"),
    "saida": ("#b91c1c", "#ef4444"),
    "aviso": ("#b45309", "#f59e0b"),
    "neutro": ("#334155", "#64748b"),
}

FONTES = {
    "titulo_app": ("Sans", 22, "bold"),
    "titulo_secao": ("Sans", 20, "bold"),
    "subtitulo": ("Sans", 15, "bold"),
    "label_campo": ("Sans", 14),
    "label_status": ("Sans", 13),
    "kpi_titulo": ("Sans", 13),
    "kpi_valor": ("Sans", 22, "bold"),
    "botao": ("Sans", 13, "bold"),
    "mono_tabela": ("Monospace", 13),
    "aba_tabview": ("Sans", 14, "bold"),
}

ESTILOS: dict[str, dict[str, Any]] = {
    "barra_lateral": {"fg_color": CORES["fundo_sidebar"], "corner_radius": 12},
    "card": {
        "fg_color": CORES["fundo_card"],
        "border_color": CORES["borda_suave"],
        "border_width": 1,
        "corner_radius": 12,
    },
    "card_kpi": {
        "fg_color": CORES["fundo_card_destaque"],
        "border_color": CORES["borda_suave"],
        "border_width": 1,
        "corner_radius": 10,
    },
    "lista_rolavel": {"fg_color": CORES["fundo_card"], "corner_radius": 10},
    "titulo_app": {"font": FONTES["titulo_app"], "text_color": CORES["texto_principal"]},
    "titulo_secao": {"font": FONTES["titulo_secao"], "text_color": CORES["texto_principal"]},
    "subtitulo": {"font": FONTES["subtitulo"], "text_color": CORES["texto_secundario"]},
    "label_campo": {"font": FONTES["label_campo"], "text_color": CORES["texto_principal"]},
    "label_muted": {"font": FONTES["label_status"], "text_color": CORES["texto_secundario"]},
    "kpi_titulo": {"font": FONTES["kpi_titulo"], "text_color": CORES["texto_secundario"]},
    "kpi_entrada": {"font": FONTES["kpi_valor"], "text_color": CORES["entrada"]},
    "kpi_saida": {"font": FONTES["kpi_valor"], "text_color": CORES["saida"]},
    "kpi_saldo": {"font": FONTES["kpi_valor"], "text_color": CORES["texto_principal"]},
    "texto_tabela": {"font": FONTES["mono_tabela"], "text_color": CORES["texto_principal"]},
    "status_ok": {"font": FONTES["label_status"], "text_color": CORES["entrada"]},
    "status_erro": {"font": FONTES["label_status"], "text_color": CORES["saida"]},
    "status_aviso": {"font": FONTES["label_status"], "text_color": CORES["aviso"]},
    "campo_texto": {
        "font": FONTES["label_campo"],
        "fg_color": CORES["fundo_card_destaque"],
        "border_color": CORES["borda_suave"],
        "text_color": CORES["texto_principal"],
        "corner_radius": 8,
        "height": 38,
    },
    "menu_selecao": {
        "font": FONTES["label_campo"],
        "fg_color": CORES["fundo_card_destaque"],
        "button_color": CORES["neutro"],
        "button_hover_color": CORES["texto_secundario"],
        "text_color": CORES["texto_principal"],
        "corner_radius": 8,
        "height": 38,
    },
    "botao_primario": {
        "font": FONTES["botao"],
        "fg_color": ("#1f7a4c", "#1f7a4c"),
        "hover_color": ("#165c39", "#144d30"),
        "text_color": ("#ffffff", "#ffffff"),
        "corner_radius": 8,
        "height": 38,
    },
    "botao_secundario": {
        "font": FONTES["botao"],
        "fg_color": ("#334155", "#334155"),
        "hover_color": ("#1e293b", "#475569"),
        "text_color": ("#ffffff", "#ffffff"),
        "corner_radius": 8,
        "height": 38,
    },
    "botao_perigo": {
        "font": FONTES["botao"],
        "fg_color": ("#8b2635", "#8b2635"),
        "hover_color": ("#641b26", "#52141e"),
        "text_color": ("#ffffff", "#ffffff"),
        "corner_radius": 8,
        "height": 34,
    },
}


def estilo_com(chave: str, **overrides: Any) -> dict[str, Any]:
    base = dict(ESTILOS[chave])
    base.update(overrides)
    return base