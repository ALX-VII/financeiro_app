"""Interface gráfica (CustomTkinter) conectada ao banco.py e ao tema.py."""

from __future__ import annotations

from datetime import datetime
import customtkinter as ctk

from banco import (
    adicionar_categoria,
    adicionar_lancamento,
    formatar_data_br,
    inicializar_planilha,
    listar_categorias,
    listar_lancamentos,
    remover_categoria,
    remover_lancamento,
    resumo_financeiro,
)
from tema import CORES, ESTILOS, FONTES, estilo_com

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


def _fmt_moeda(valor: float) -> str:
    texto = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"


class Aplicativo(ctk.CTk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Controle Financeiro")
        self.geometry("1040x660")
        self.minsize(880, 580)

        inicializar_planilha(verbose=False)

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._construir_sidebar()
        self._construir_abas()

        self.atualizar_lista_categorias()
        self.sincronizar_categorias_lancamento()
        self.atualizar_relatorios()

    def _construir_sidebar(self) -> None:
        self.barra_lateral = ctk.CTkFrame(self, width=190, **ESTILOS["barra_lateral"])
        self.barra_lateral.grid(row=0, column=0, sticky="nsew", padx=(12, 0), pady=12)
        self.barra_lateral.grid_rowconfigure(2, weight=1)

        ctk.CTkLabel(
            self.barra_lateral, text="FINANÇAS", **ESTILOS["titulo_app"]
        ).grid(row=0, column=0, padx=16, pady=(18, 4), sticky="w")

        ctk.CTkLabel(
            self.barra_lateral,
            text="Excel + CustomTkinter",
            **ESTILOS["label_muted"],
        ).grid(row=1, column=0, padx=16, pady=(0, 12), sticky="w")

        self.switch_mododark = ctk.CTkSwitch(
            self.barra_lateral,
            text="Modo escuro",
            command=self.mudar_modo_dark,
        )
        self.switch_mododark.select()
        self.switch_mododark.grid(row=3, column=0, sticky="sw", padx=16, pady=16)

    def _construir_abas(self) -> None:
        kwargs_tabview: dict[str, object] = {"command": self._ao_trocar_aba}
        if "aba_tabview" in FONTES:
            kwargs_tabview["segmented_button_font"] = FONTES["aba_tabview"]

        try:
            self.janela_abas = ctk.CTkTabview(self, **kwargs_tabview)
        except TypeError:
            self.janela_abas = ctk.CTkTabview(self, command=self._ao_trocar_aba)
            segmented = getattr(self.janela_abas, "_segmented_button", None)
            if segmented is not None and "aba_tabview" in FONTES:
                segmented.configure(font=FONTES["aba_tabview"])

        self.janela_abas.grid(row=0, column=1, sticky="nsew", padx=12, pady=12)

        self.janela_abas.add("LANÇAR")
        self.janela_abas.add("CATEGORIAS")
        self.janela_abas.add("RELATÓRIOS")

        self._construir_aba_lancar()
        self._construir_aba_categorias()
        self._construir_aba_relatorios()

    def _ao_trocar_aba(self) -> None:
        aba_atual = self.janela_abas.get()
        if aba_atual == "LANÇAR":
            self.sincronizar_categorias_lancamento()
        elif aba_atual == "RELATÓRIOS":
            self.atualizar_relatorios()

    # ------------------------------------------------------------------
    # ABA 1: LANÇAR
    # ------------------------------------------------------------------
    def _construir_aba_lancar(self) -> None:
        aba = self.janela_abas.tab("LANÇAR")
        aba.grid_columnconfigure(0, weight=1)

        card = ctk.CTkFrame(aba, **ESTILOS["card"])
        card.grid(row=0, column=0, sticky="ew", padx=8, pady=8)
        card.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(card, text="Novo Lançamento", **ESTILOS["titulo_secao"]).grid(
            row=0, column=0, columnspan=2, padx=16, pady=(14, 10), sticky="w"
        )

        ctk.CTkLabel(card, text="Data:", **ESTILOS["label_campo"]).grid(
            row=1, column=0, padx=16, pady=8, sticky="w"
        )
        self.campo_data = ctk.CTkEntry(
            card, placeholder_text="DD/MM/AAAA", **ESTILOS["campo_texto"]
        )
        self.campo_data.insert(0, datetime.now().strftime("%d/%m/%Y"))
        self.campo_data.grid(row=1, column=1, padx=16, pady=8, sticky="ew")

        ctk.CTkLabel(card, text="Tipo:", **ESTILOS["label_campo"]).grid(
            row=2, column=0, padx=16, pady=8, sticky="w"
        )
        self.menu_tipo_lan = ctk.CTkOptionMenu(
            card,
            values=["Saída", "Entrada"],
            command=lambda _t: self.sincronizar_categorias_lancamento(),
            **ESTILOS["menu_selecao"],
        )
        self.menu_tipo_lan.grid(row=2, column=1, padx=16, pady=8, sticky="ew")

        ctk.CTkLabel(card, text="Categoria:", **ESTILOS["label_campo"]).grid(
            row=3, column=0, padx=16, pady=8, sticky="w"
        )
        self.menu_categoria_lan = ctk.CTkOptionMenu(
            card, values=["Sem categorias"], **ESTILOS["menu_selecao"]
        )
        self.menu_categoria_lan.grid(row=3, column=1, padx=16, pady=8, sticky="ew")

        ctk.CTkLabel(card, text="Valor (R$):", **ESTILOS["label_campo"]).grid(
            row=4, column=0, padx=16, pady=8, sticky="w"
        )
        self.campo_valor = ctk.CTkEntry(
            card, placeholder_text="Ex.: 45,90", **ESTILOS["campo_texto"]
        )
        self.campo_valor.grid(row=4, column=1, padx=16, pady=8, sticky="ew")

        ctk.CTkLabel(card, text="Descrição:", **ESTILOS["label_campo"]).grid(
            row=5, column=0, padx=16, pady=8, sticky="w"
        )
        self.campo_descricao = ctk.CTkEntry(
            card, placeholder_text="Opcional (ex.: supermercado)", **ESTILOS["campo_texto"]
        )
        self.campo_descricao.grid(row=5, column=1, padx=16, pady=8, sticky="ew")

        acoes = ctk.CTkFrame(card, fg_color="transparent")
        acoes.grid(row=6, column=0, columnspan=2, padx=16, pady=(10, 14), sticky="ew")

        ctk.CTkButton(
            acoes,
            text="SALVAR LANÇAMENTO",
            command=self.salvar_lancamento_ui,
            **estilo_com("botao_primario", width=210),
        ).pack(side="left")

        self.label_status_lan = ctk.CTkLabel(
            acoes, text="", **ESTILOS["label_muted"]
        )
        self.label_status_lan.pack(side="left", padx=14)

    def sincronizar_categorias_lancamento(self) -> None:
        tipo_selecionado = self.menu_tipo_lan.get()
        categorias = listar_categorias()

        filtradas = [nome for nome, tipo in categorias if tipo == tipo_selecionado]
        if not filtradas:
            filtradas = [nome for nome, _ in categorias]

        if not filtradas:
            self.menu_categoria_lan.configure(values=["Cadastre em CATEGORIAS"])
            self.menu_categoria_lan.set("Cadastre em CATEGORIAS")
            return

        atual = self.menu_categoria_lan.get()
        self.menu_categoria_lan.configure(values=filtradas)
        if atual in filtradas:
            self.menu_categoria_lan.set(atual)
        else:
            self.menu_categoria_lan.set(filtradas[0])

    def salvar_lancamento_ui(self) -> None:
        categoria = self.menu_categoria_lan.get()
        if categoria == "Cadastre em CATEGORIAS":
            self._set_status(self.label_status_lan, "Cadastre uma categoria primeiro.", "erro")
            return

        ok, msg = adicionar_lancamento(
            data=self.campo_data.get(),
            categoria=categoria,
            tipo=self.menu_tipo_lan.get(),
            valor=self.campo_valor.get(),
            descricao=self.campo_descricao.get(),
        )
        if ok:
            self.campo_valor.delete(0, "end")
            self.campo_descricao.delete(0, "end")
            self._set_status(self.label_status_lan, msg, "ok")
            self.atualizar_relatorios()
        else:
            self._set_status(self.label_status_lan, msg, "erro")

    # ------------------------------------------------------------------
    # ABA 2: CATEGORIAS
    # ------------------------------------------------------------------
    def _construir_aba_categorias(self) -> None:
        aba = self.janela_abas.tab("CATEGORIAS")
        aba.grid_columnconfigure(0, weight=1)
        aba.grid_rowconfigure(1, weight=1)

        form = ctk.CTkFrame(aba, **ESTILOS["card"])
        form.grid(row=0, column=0, sticky="ew", padx=8, pady=8)
        form.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(form, text="Categorias", **ESTILOS["titulo_secao"]).grid(
            row=0, column=0, columnspan=2, padx=16, pady=(14, 8), sticky="w"
        )

        ctk.CTkLabel(form, text="Nome:", **ESTILOS["label_campo"]).grid(
            row=1, column=0, padx=16, pady=6, sticky="w"
        )
        self.campo_nome_cat = ctk.CTkEntry(
            form, placeholder_text="Ex.: Mercado, Salário", **ESTILOS["campo_texto"]
        )
        self.campo_nome_cat.grid(row=1, column=1, padx=16, pady=6, sticky="ew")

        ctk.CTkLabel(form, text="Tipo:", **ESTILOS["label_campo"]).grid(
            row=2, column=0, padx=16, pady=6, sticky="w"
        )
        self.menu_tipo_cat = ctk.CTkOptionMenu(
            form, values=["Saída", "Entrada"], **ESTILOS["menu_selecao"]
        )
        self.menu_tipo_cat.grid(row=2, column=1, padx=16, pady=6, sticky="w")

        acoes = ctk.CTkFrame(form, fg_color="transparent")
        acoes.grid(row=3, column=0, columnspan=2, padx=16, pady=(8, 14), sticky="ew")

        ctk.CTkButton(
            acoes,
            text="ADICIONAR",
            command=self.adicionar_categoria_ui,
            **estilo_com("botao_primario", width=140),
        ).pack(side="left")

        self.label_status_cat = ctk.CTkLabel(
            acoes, text="", **ESTILOS["label_muted"]
        )
        self.label_status_cat.pack(side="left", padx=14)

        self.frame_lista_categorias = ctk.CTkScrollableFrame(
            aba, label_text="Categorias cadastradas", **ESTILOS["lista_rolavel"]
        )
        self.frame_lista_categorias.grid(row=1, column=0, sticky="nsew", padx=8, pady=8)
        self.frame_lista_categorias.grid_columnconfigure(0, weight=1)

    def atualizar_lista_categorias(self) -> None:
        for widget in self.frame_lista_categorias.winfo_children():
            widget.destroy()

        categorias = listar_categorias()
        if not categorias:
            ctk.CTkLabel(
                self.frame_lista_categorias,
                text="Nenhuma categoria cadastrada ainda.",
                **ESTILOS["label_muted"],
            ).grid(row=0, column=0, padx=12, pady=12, sticky="w")
            return

        for linha, (nome, tipo) in enumerate(categorias):
            texto = f"{nome}  •  {tipo}"
            ctk.CTkLabel(
                self.frame_lista_categorias, text=texto, **ESTILOS["label_campo"]
            ).grid(row=linha, column=0, padx=12, pady=5, sticky="w")

            ctk.CTkButton(
                self.frame_lista_categorias,
                text="REMOVER",
                command=lambda n=nome: self.remover_categoria_ui(n),
                **estilo_com("botao_perigo", width=110),
            ).grid(row=linha, column=1, padx=12, pady=5, sticky="e")

    def adicionar_categoria_ui(self) -> None:
        ok, msg = adicionar_categoria(
            self.campo_nome_cat.get(), self.menu_tipo_cat.get()
        )
        if ok:
            self.campo_nome_cat.delete(0, "end")
            self._set_status(self.label_status_cat, msg, "ok")
            self.atualizar_lista_categorias()
            self.sincronizar_categorias_lancamento()
        else:
            self._set_status(self.label_status_cat, msg, "erro")

    def remover_categoria_ui(self, nome: str) -> None:
        ok, msg = remover_categoria(nome)
        self._set_status(self.label_status_cat, msg, "ok" if ok else "erro")
        if ok:
            self.atualizar_lista_categorias()
            self.sincronizar_categorias_lancamento()

    # ------------------------------------------------------------------
    # ABA 3: RELATÓRIOS
    # ------------------------------------------------------------------
    def _construir_aba_relatorios(self) -> None:
        aba = self.janela_abas.tab("RELATÓRIOS")
        aba.grid_columnconfigure(0, weight=1)
        aba.grid_rowconfigure(2, weight=1)

        kpis = ctk.CTkFrame(aba, fg_color="transparent")
        kpis.grid(row=0, column=0, sticky="ew", padx=8, pady=(8, 4))
        kpis.grid_columnconfigure((0, 1, 2), weight=1, uniform="kpi")

        self.lbl_kpi_entradas = self._criar_card_kpi(kpis, 0, "Entradas", "kpi_entrada")
        self.lbl_kpi_saidas = self._criar_card_kpi(kpis, 1, "Saídas", "kpi_saida")
        self.lbl_kpi_saldo = self._criar_card_kpi(kpis, 2, "Saldo", "kpi_saldo")

        filtros = ctk.CTkFrame(aba, **ESTILOS["card"])
        filtros.grid(row=1, column=0, sticky="ew", padx=8, pady=6)

        ctk.CTkLabel(filtros, text="Tipo:", **ESTILOS["label_campo"]).pack(
            side="left", padx=(14, 6), pady=10
        )
        self.filtro_tipo = ctk.CTkOptionMenu(
            filtros,
            values=["Todos", "Entrada", "Saída"],
            command=lambda _v: self.atualizar_relatorios(),
            **estilo_com("menu_selecao", width=130),
        )
        self.filtro_tipo.pack(side="left", padx=(0, 14), pady=10)

        ctk.CTkLabel(filtros, text="Mês:", **ESTILOS["label_campo"]).pack(
            side="left", padx=(0, 6), pady=10
        )
        self.filtro_mes = ctk.CTkOptionMenu(
            filtros,
            values=["Todos"],
            command=lambda _v: self.atualizar_relatorios(),
            **estilo_com("menu_selecao", width=130),
        )
        self.filtro_mes.pack(side="left", padx=(0, 14), pady=10)

        ctk.CTkButton(
            filtros,
            text="ATUALIZAR",
            command=self.atualizar_relatorios,
            **estilo_com("botao_secundario", width=125),
        ).pack(side="right", padx=14, pady=10)

        self.frame_lista_lancamentos = ctk.CTkScrollableFrame(
            aba, label_text="Lançamentos registrados", **ESTILOS["lista_rolavel"]
        )
        self.frame_lista_lancamentos.grid(row=2, column=0, sticky="nsew", padx=8, pady=8)
        self.frame_lista_lancamentos.grid_columnconfigure(0, weight=1)

    def _criar_card_kpi(
        self, parent: ctk.CTkFrame, col: int, titulo: str, estilo_valor: str
    ) -> ctk.CTkLabel:
        card = ctk.CTkFrame(parent, **ESTILOS["card_kpi"])
        card.grid(row=0, column=col, sticky="ew", padx=4)

        ctk.CTkLabel(card, text=titulo, **ESTILOS["kpi_titulo"]).pack(
            anchor="w", padx=14, pady=(10, 2)
        )
        lbl = ctk.CTkLabel(card, text="R$ 0,00", **ESTILOS[estilo_valor])
        lbl.pack(anchor="w", padx=14, pady=(0, 12))
        return lbl

    def atualizar_relatorios(self) -> None:
        todos = listar_lancamentos()
        meses = sorted({item["data"][:7] for item in todos if len(item["data"]) >= 7}, reverse=True)
        valores_mes = ["Todos"] + meses
        mes_atual = self.filtro_mes.get()
        self.filtro_mes.configure(values=valores_mes)
        if mes_atual not in valores_mes:
            self.filtro_mes.set("Todos")

        filtrados = listar_lancamentos(
            tipo_filtro=self.filtro_tipo.get(),
            mes_filtro=self.filtro_mes.get(),
        )

        resumo = resumo_financeiro(filtrados)
        self.lbl_kpi_entradas.configure(text=_fmt_moeda(resumo["entradas"]))
        self.lbl_kpi_saidas.configure(text=_fmt_moeda(resumo["saidas"]))
        cor_saldo = CORES["entrada"] if resumo["saldo"] >= 0 else CORES["saida"]
        self.lbl_kpi_saldo.configure(text=_fmt_moeda(resumo["saldo"]), text_color=cor_saldo)

        for widget in self.frame_lista_lancamentos.winfo_children():
            widget.destroy()

        if not filtrados:
            ctk.CTkLabel(
                self.frame_lista_lancamentos,
                text="Nenhum lançamento para o filtro selecionado.",
                **ESTILOS["label_muted"],
            ).grid(row=0, column=0, padx=12, pady=12, sticky="w")
            return

        for idx, item in enumerate(filtrados):
            sinal = "+" if item["tipo"] == "Entrada" else "-"
            desc = f" — {item['descricao']}" if item["descricao"] else ""
            data_br = formatar_data_br(item["data"])
            texto = (
                f"{data_br}  |  {item['categoria']}  |  "
                f"{sinal}{_fmt_moeda(item['valor'])}{desc}"
            )
            cor_item = CORES["entrada"] if item["tipo"] == "Entrada" else CORES["saida"]

            ctk.CTkLabel(
                self.frame_lista_lancamentos,
                text=texto,
                **estilo_com("texto_tabela", text_color=cor_item),
            ).grid(row=idx, column=0, padx=12, pady=5, sticky="w")

            ctk.CTkButton(
                self.frame_lista_lancamentos,
                text="EXCLUIR",
                command=lambda reg_id=item["id"]: self.remover_lancamento_ui(reg_id),
                **estilo_com("botao_perigo", width=95),
            ).grid(row=idx, column=1, padx=12, pady=5, sticky="e")

    def remover_lancamento_ui(self, identificador: str | int) -> None:
        ok, _ = remover_lancamento(identificador)
        if ok:
            self.atualizar_relatorios()

    @staticmethod
    def _set_status(label: ctk.CTkLabel, msg: str, nivel: str) -> None:
        estilo = {
            "ok": ESTILOS["status_ok"],
            "erro": ESTILOS["status_erro"],
            "aviso": ESTILOS["status_aviso"],
        }.get(nivel, ESTILOS["label_muted"])
        label.configure(text=msg, **estilo)

    def mudar_modo_dark(self) -> None:
        if self.switch_mododark.get() == 1:
            ctk.set_appearance_mode("Dark")
        else:
            ctk.set_appearance_mode("Light")


if __name__ == "__main__":
    janela = Aplicativo()
    janela.mainloop()