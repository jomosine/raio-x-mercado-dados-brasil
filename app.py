from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Mota Neto Sistemas Inteligentes • Raio-X Dados Brasil",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT_DIR = Path(__file__).resolve().parent
DATA_PATH = ROOT_DIR / "data" / "processed" / "state_of_data_limpo.csv"
FIGURES_DIR = ROOT_DIR / "outputs" / "figures"

EDICAO_ORDER = ["2019", "2021", "2022", "2023", "2024-2025", "2025-2026"]
SENIORIDADE_ORDER = ["Júnior", "Pleno", "Sênior", "Especialista/Staff+", "Gestor"]
EXP_ORDER = [
    "Menos de 1 ano",
    "1 a 2 anos",
    "3 a 6 anos",
    "7 a 10 anos",
    "Mais de 10 anos",
]
FORMACAO_ORDER = [
    "Não tenho graduação formal",
    "Estudante de Graduação",
    "Graduação/Bacharelado",
    "Pós-graduação",
    "Mestrado",
    "Doutorado ou Phd",
]
MODELO_ORDER = ["Remoto", "Híbrido flexível", "Híbrido fixo", "Presencial"]

NAV_ITEMS = [
    ("painel", "⊞ Painel"),
    ("perfil", "◉ Perfil"),
    ("salario", "◈ Salários"),
    ("modelo", "⇄ Modelo"),
    ("carreira", "✦ Carreira & IA"),
    ("simulador", "◎ Simulador"),
    ("metodologia", "☰ Metodologia"),
]

QUICK_CARGOS = [
    "Todos",
    "Analista de Dados",
    "Engenheiro(a) de Dados",
    "Cientista de Dados",
    "Analista de BI",
    "Eng. de ML / IA",
]

CHART_COLORS = ["#10B981", "#38BDF8", "#FACC15", "#A78BFA", "#FB7185", "#94A3B8"]


@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df["nivel_carreira"] = df["senioridade"]
    is_gestor = df["gestor"].eq(True) & df["nivel_carreira"].isna()
    df.loc[is_gestor, "nivel_carreira"] = "Gestor"
    return df


def format_brl(value: float) -> str:
    if pd.isna(value):
        return "—"
    return f"R$ {value:,.0f}".replace(",", ".")


def style_plotly(fig, height: int = 370):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(12, 29, 54, 0.0)",
        plot_bgcolor="rgba(12, 29, 54, 0.0)",
        font=dict(color="#E2E8F0", size=12),
        title_font=dict(color="#F8FAFC", size=15),
        margin=dict(l=12, r=24, t=48, b=24),
        height=height,
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#CBD5E1")),
    )
    fig.update_xaxes(gridcolor="rgba(148, 163, 184, 0.12)", zerolinecolor="rgba(148, 163, 184, 0.18)")
    fig.update_yaxes(gridcolor="rgba(148, 163, 184, 0.12)", zerolinecolor="rgba(148, 163, 184, 0.18)")
    return fig


def inject_custom_css() -> None:
    st.markdown(
        """
        <style>
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(10px); }
            to   { opacity: 1; transform: translateY(0); }
        }
        @keyframes pulseDot {
            0%, 100% { opacity: 1; transform: scale(1); }
            50%      { opacity: 0.45; transform: scale(1.25); }
        }

        .stApp {
            background-color: #061121;
            color: #F8FAFC;
        }
        header[data-testid="stHeader"] {
            background: rgba(6, 17, 33, 0.0);
        }
        #MainMenu, footer {
            visibility: hidden;
        }
        .block-container {
            padding-top: 0.75rem;
            padding-bottom: 2.5rem;
            max-width: 1280px;
        }

        /* Top Navigation Shell */
        .topbar-wrap {
            background: #08162B;
            border: 1px solid #132848;
            border-radius: 14px;
            padding: 0.65rem 1.15rem;
            margin-bottom: 1.1rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1rem;
        }
        .brand-box {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }
        .brand-avatar {
            width: 38px;
            height: 38px;
            border-radius: 50%;
            border: 2px solid #FACC15;
            background: rgba(250, 204, 21, 0.08);
            color: #FACC15;
            font-weight: 800;
            font-size: 0.88rem;
            display: flex;
            align-items: center;
            justify-content: center;
            letter-spacing: 0.03em;
            flex-shrink: 0;
        }
        .brand-title {
            color: #F8FAFC;
            font-size: 0.96rem;
            font-weight: 700;
            line-height: 1.15;
            margin: 0;
        }
        .brand-sub {
            color: #FACC15;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            margin-top: 2px;
        }
        .status-pill {
            background: #0C1D36;
            border: 1px solid #1E3A5F;
            color: #E2E8F0;
            font-size: 0.8rem;
            font-weight: 600;
            padding: 0.42rem 0.85rem;
            border-radius: 999px;
            white-space: nowrap;
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
        }
        .pulse-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #10B981;
            display: inline-block;
            animation: pulseDot 2s infinite ease-in-out;
        }

        /* Top Navigation Tabs styled as emerald pills */
        div[data-baseweb="tab-list"] {
            gap: 0.45rem;
            background: transparent;
            border-bottom: none !important;
            margin-bottom: 0.75rem;
            flex-wrap: wrap;
        }
        div[data-baseweb="tab-highlight"],
        div[data-baseweb="tab-border"] {
            display: none !important;
        }
        button[data-baseweb="tab"] {
            background-color: transparent !important;
            border: 1px solid #162C4E !important;
            color: #94A3B8 !important;
            border-radius: 10px !important;
            padding: 0.45rem 0.95rem !important;
            font-size: 0.86rem !important;
            font-weight: 600 !important;
            transition: all 0.15s ease !important;
        }
        button[data-baseweb="tab"]:hover {
            background-color: #0C1D36 !important;
            color: #F8FAFC !important;
            border-color: #254675 !important;
        }
        button[data-baseweb="tab"][aria-selected="true"] {
            background-color: #10B981 !important;
            border-color: #10B981 !important;
            color: #042016 !important;
            font-weight: 700 !important;
        }
        button[data-baseweb="tab"][aria-selected="true"] p {
            color: #042016 !important;
            font-weight: 700 !important;
        }

        /* Buttons */
        div.stButton > button[kind="primary"] {
            background-color: #10B981 !important;
            border-color: #10B981 !important;
            color: #042016 !important;
            font-weight: 700 !important;
            border-radius: 10px !important;
            transition: transform 0.15s ease, box-shadow 0.15s ease !important;
        }
        div.stButton > button[kind="primary"]:hover {
            transform: translateY(-1px);
            box-shadow: 0 4px 14px rgba(16, 185, 129, 0.28);
        }
        div.stButton > button[kind="secondary"] {
            background-color: transparent !important;
            border-color: #162C4E !important;
            color: #94A3B8 !important;
            border-radius: 10px !important;
            transition: all 0.15s ease !important;
        }
        div.stButton > button[kind="secondary"]:hover {
            background-color: #0C1D36 !important;
            color: #F8FAFC !important;
            border-color: #254675 !important;
        }

        /* Page heading & cards with entrance + hover animations */
        .section-head-title {
            font-size: 1.75rem;
            font-weight: 800;
            color: #F8FAFC;
            margin: 0 0 0.2rem 0;
            animation: fadeInUp 0.35s ease-out;
        }
        .section-head-sub {
            font-size: 0.92rem;
            color: #94A3B8;
            margin: 0;
            animation: fadeInUp 0.4s ease-out;
        }
        .featured-banner {
            background: linear-gradient(135deg, #0B1B33 0%, #0D2240 100%);
            border: 1px solid #173157;
            border-radius: 14px;
            padding: 1.35rem 1.6rem;
            margin: 0.9rem 0 1rem 0;
            animation: fadeInUp 0.42s ease-out;
            transition: border-color 0.2s ease, transform 0.2s ease;
        }
        .featured-banner:hover {
            border-color: #264B80;
        }
        .yellow-pill {
            display: inline-block;
            background: #FACC15;
            color: #0F172A;
            font-size: 0.76rem;
            font-weight: 800;
            padding: 0.25rem 0.75rem;
            border-radius: 999px;
            margin-bottom: 0.7rem;
        }
        .banner-title {
            color: #F8FAFC;
            font-size: 1.2rem;
            font-weight: 700;
            margin: 0 0 0.35rem 0;
        }
        .banner-desc {
            color: #94A3B8;
            font-size: 0.91rem;
            margin: 0;
            line-height: 1.5;
        }

        /* 2x2 KPI Grid Cards */
        .kpi-card {
            background: #0C1D36;
            border: 1px solid #162C4E;
            border-radius: 14px;
            padding: 1.15rem 1.35rem;
            margin-bottom: 1rem;
            animation: fadeInUp 0.45s ease-out;
            transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
        }
        .kpi-card:hover {
            transform: translateY(-3px);
            border-color: #274B7E;
            box-shadow: 0 8px 24px rgba(2, 8, 23, 0.45);
        }
        .kpi-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 0.55rem;
        }
        .kpi-label {
            color: #94A3B8;
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.06em;
            text-transform: uppercase;
        }
        .kpi-icon {
            width: 32px;
            height: 32px;
            border-radius: 9px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.95rem;
            font-weight: 700;
        }
        .icon-green { background: rgba(16, 185, 129, 0.14); color: #10B981; border: 1px solid rgba(16, 185, 129, 0.28); }
        .icon-blue  { background: rgba(56, 189, 248, 0.14); color: #38BDF8; border: 1px solid rgba(56, 189, 248, 0.28); }
        .icon-amber { background: rgba(250, 204, 21, 0.14); color: #FACC15; border: 1px solid rgba(250, 204, 21, 0.28); }
        .icon-teal  { background: rgba(45, 212, 191, 0.14); color: #2DD4BF; border: 1px solid rgba(45, 212, 191, 0.28); }
        .kpi-value {
            color: #F8FAFC;
            font-size: 2rem;
            font-weight: 800;
            line-height: 1.1;
            margin-bottom: 0.4rem;
        }
        .kpi-footer {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.5rem;
            flex-wrap: wrap;
        }
        .kpi-sub {
            color: #64748B;
            font-size: 0.82rem;
        }
        .delta-badge {
            font-size: 0.76rem;
            font-weight: 700;
            padding: 0.16rem 0.55rem;
            border-radius: 999px;
        }
        .delta-up   { background: rgba(16, 185, 129, 0.14); color: #34D399; border: 1px solid rgba(16, 185, 129, 0.25); }
        .delta-down { background: rgba(251, 113, 133, 0.14); color: #FB7185; border: 1px solid rgba(251, 113, 133, 0.25); }
        .delta-flat { background: rgba(148, 163, 184, 0.14); color: #CBD5E1; border: 1px solid rgba(148, 163, 184, 0.25); }

        /* Insight & panel cards */
        .panel-card {
            background: #0C1D36;
            border: 1px solid #162C4E;
            border-radius: 14px;
            padding: 1.2rem 1.4rem;
            margin-bottom: 1rem;
            animation: fadeInUp 0.45s ease-out;
            transition: border-color 0.2s ease;
        }
        .panel-card:hover {
            border-color: #244575;
        }
        .insight-card {
            background: #0C1D36;
            border: 1px solid #162C4E;
            border-left: 4px solid #10B981;
            padding: 0.95rem 1.15rem;
            border-radius: 10px;
            margin-bottom: 1rem;
            font-size: 0.94rem;
            color: #CBD5E1;
            animation: fadeInUp 0.38s ease-out;
        }
        .insight-card strong {
            color: #F8FAFC;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_topbar(edicao_ref: str) -> None:
    st.markdown(
        f"""
        <div class="topbar-wrap">
            <div class="brand-box">
                <div class="brand-avatar">MN</div>
                <div>
                    <div class="brand-title">Mota Neto Sistemas Inteligentes</div>
                    <div class="brand-sub">RAIO-X DADOS BRASIL</div>
                </div>
            </div>
            <div class="status-pill"><span class="pulse-dot"></span> Edição {edicao_ref} • State of Data</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


@st.cache_data
def to_csv_bytes(df_out: pd.DataFrame) -> bytes:
    return df_out.to_csv(index=False).encode("utf-8-sig")


def apply_filters(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, str, str]:
    with st.container():
        f1, f2, f3, f4, f5, f6 = st.columns([1.05, 1.0, 1.25, 1.25, 0.9, 1.15])
        edicao_ref = f1.selectbox(
            "Edição atual",
            options=list(reversed(EDICAO_ORDER)),
            index=0,
        )
        comp_options = [e for e in reversed(EDICAO_ORDER) if e != edicao_ref]
        default_comp_idx = comp_options.index("2021") if "2021" in comp_options else 0
        edicao_comp = f2.selectbox(
            "Comparar com",
            options=comp_options,
            index=default_comp_idx,
        )

        regioes_disp = ["Todas"] + [
            r for r in ["Sudeste", "Sul", "Nordeste", "Centro-Oeste", "Norte", "Exterior"]
            if r in df["regiao"].dropna().unique()
        ]
        regiao_sel = f3.selectbox("Região", options=regioes_disp, index=0)

        niveis_disp = ["Todos"] + [n for n in SENIORIDADE_ORDER if n in df["nivel_carreira"].dropna().unique()]
        nivel_sel = f4.selectbox("Senioridade", options=niveis_disp, index=0)

        with f5:
            st.markdown("<div style='height: 1.7rem;'></div>", unsafe_allow_html=True)
            apenas_ativos = st.toggle("Ativos", value=True, help="Apenas ativos no mercado com salário informado")

        df_filt = df.copy()
        if apenas_ativos:
            df_filt = df_filt[df_filt["ativo_no_mercado"] == True]
        if regiao_sel != "Todas":
            df_filt = df_filt[df_filt["regiao"] == regiao_sel]
        if nivel_sel != "Todos":
            df_filt = df_filt[df_filt["nivel_carreira"] == nivel_sel]

        quick_cargo = st.session_state.get("quick_cargo", "Todos")
        if quick_cargo != "Todos":
            df_filt_quick = df_filt[df_filt["cargo_grupo"] == quick_cargo]
        else:
            df_filt_quick = df_filt

        df_ref = df_filt_quick[df_filt_quick["edicao"] == edicao_ref].copy()
        df_comp = df_filt_quick[df_filt_quick["edicao"] == edicao_comp].copy()

        with f6:
            st.markdown("<div style='height: 1.65rem;'></div>", unsafe_allow_html=True)
            st.download_button(
                "⬇ Exportar CSV",
                data=to_csv_bytes(df_ref if not df_ref.empty else df_filt_quick),
                file_name=f"state_of_data_{edicao_ref}_filtrado.csv",
                mime="text/csv",
                use_container_width=True,
                help="Baixa o recorte filtrado da edição selecionada",
            )

    return df_filt_quick, df_ref, df_comp, edicao_ref, edicao_comp


def kpi_card_html(label: str, value: str, sub: str, delta_text: str, delta_cls: str, icon: str, icon_cls: str) -> str:
    badge = f'<span class="delta-badge {delta_cls}">{delta_text}</span>' if delta_text else ""
    return f"""
    <div class="kpi-card">
        <div class="kpi-top">
            <div class="kpi-label">{label}</div>
            <div class="kpi-icon {icon_cls}">{icon}</div>
        </div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-footer">
            <span class="kpi-sub">{sub}</span>
            {badge}
        </div>
    </div>
    """


def render_painel(df_filt: pd.DataFrame, df_ref: pd.DataFrame, df_comp: pd.DataFrame, edicao_ref: str, edicao_comp: str) -> None:
    if "quick_cargo" not in st.session_state:
        st.session_state.quick_cargo = "Todos"

    head_l, head_r = st.columns([3.8, 1.3])
    with head_l:
        st.markdown(
            f"""
            <h1 class="section-head-title">Painel do Mercado de Dados</h1>
            <p class="section-head-sub">Visão dinâmica de salários, senioridade, remoto e IA ({edicao_ref} vs {edicao_comp}).</p>
            """,
            unsafe_allow_html=True,
        )
    with head_r:
        st.markdown(
            '<div style="text-align:right; padding-top:0.65rem;">'
            '<span class="yellow-pill" style="margin:0;">6 Edições • 22.686 Respostas</span>'
            '</div>',
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="featured-banner">
            <div class="yellow-pill">✦ State of Data Brazil • 2019 a 2025/26</div>
            <div class="banner-title">22.686 respostas harmonizadas em 6 edições da pesquisa!</div>
            <p class="banner-desc">
                Use os filtros rápidos abaixo para recalcular todos os indicadores por cargo instantaneamente,
                ou navegue pelas abas para ver gráficos animados e o simulador de carreira.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Quick-filter pills
    qcols = st.columns(len(QUICK_CARGOS))
    for i, cargo_opt in enumerate(QUICK_CARGOS):
        is_sel = st.session_state.quick_cargo == cargo_opt
        short_lbl = cargo_opt.replace("Engenheiro(a) de Dados", "Eng. Dados").replace("Cientista de Dados", "Cientista").replace("Analista de Dados", "Analista Dados")
        if qcols[i].button(
            short_lbl,
            key=f"quick_{cargo_opt}",
            type="primary" if is_sel else "secondary",
            use_container_width=True,
        ):
            st.session_state.quick_cargo = cargo_opt
            st.rerun()

    st.markdown("<div style='height: 0.4rem;'></div>", unsafe_allow_html=True)

    # Compute KPIs + deltas
    n_ref, n_comp = len(df_ref), len(df_comp)
    diff_n = n_ref - n_comp
    delta_n_txt = f"{'+' if diff_n >= 0 else ''}{diff_n:,} vs {edicao_comp}".replace(",", ".")
    delta_n_cls = "delta-up" if diff_n > 0 else ("delta-down" if diff_n < 0 else "delta-flat")

    sal_ref = df_ref["salario_estimado"].median() if not df_ref.empty else float("nan")
    sal_comp = df_comp["salario_estimado"].median() if not df_comp.empty else float("nan")
    if pd.notna(sal_ref) and pd.notna(sal_comp) and sal_comp > 0:
        pct_sal = ((sal_ref - sal_comp) / sal_comp) * 100
        delta_sal_txt = f"{'+' if pct_sal >= 0 else ''}{pct_sal:.1f}% vs {edicao_comp}"
        delta_sal_cls = "delta-up" if pct_sal > 0 else ("delta-down" if pct_sal < 0 else "delta-flat")
    else:
        delta_sal_txt, delta_sal_cls = f"Base {edicao_ref}", "delta-flat"

    mod_ref = df_ref["modelo_atual"].dropna()
    mod_comp = df_comp["modelo_atual"].dropna()
    pct_rem_ref = (mod_ref.eq("Remoto").mean() * 100) if not mod_ref.empty else float("nan")
    pct_rem_comp = (mod_comp.eq("Remoto").mean() * 100) if not mod_comp.empty else float("nan")
    if pd.notna(pct_rem_ref) and pd.notna(pct_rem_comp):
        diff_rem = pct_rem_ref - pct_rem_comp
        delta_rem_txt = f"{'+' if diff_rem >= 0 else ''}{diff_rem:.1f} p.p. vs {edicao_comp}"
        delta_rem_cls = "delta-up" if diff_rem > 0 else ("delta-down" if diff_rem < 0 else "delta-flat")
    else:
        delta_rem_txt, delta_rem_cls = "Sem comp. anterior", "delta-flat"

    ia_ref = df_ref["usa_ia_generativa"].dropna()
    pct_ia_ref = (ia_ref.eq("Sim").mean() * 100) if not ia_ref.empty else float("nan")
    ia_base_ed = edicao_comp if edicao_comp in {"2023", "2024-2025", "2025-2026"} else "2023"
    ia_comp_df = df_filt[df_filt["edicao"] == ia_base_ed]["usa_ia_generativa"].dropna()
    pct_ia_comp = (ia_comp_df.eq("Sim").mean() * 100) if not ia_comp_df.empty else float("nan")
    if pd.notna(pct_ia_ref) and pd.notna(pct_ia_comp) and edicao_ref != ia_base_ed:
        diff_ia = pct_ia_ref - pct_ia_comp
        delta_ia_txt = f"{'+' if diff_ia >= 0 else ''}{diff_ia:.1f} p.p. vs {ia_base_ed}"
        delta_ia_cls = "delta-up" if diff_ia > 0 else ("delta-down" if diff_ia < 0 else "delta-flat")
    else:
        delta_ia_txt, delta_ia_cls = "Bloco técnico de IA", "delta-flat"

    r1c1, r1c2 = st.columns(2)
    with r1c1:
        st.markdown(
            kpi_card_html(
                f"AMOSTRA ANALISADA ({edicao_ref})",
                f"{n_ref:,}".replace(",", "."),
                f"{len(df_filt):,} no histórico filtrado".replace(",", "."),
                delta_n_txt,
                delta_n_cls,
                "◉",
                "icon-green",
            ),
            unsafe_allow_html=True,
        )
    with r1c2:
        st.markdown(
            kpi_card_html(
                f"MEDIANA SALARIAL ({edicao_ref})",
                format_brl(sal_ref),
                "Salário mensal estimado",
                delta_sal_txt,
                delta_sal_cls,
                "R$",
                "icon-blue",
            ),
            unsafe_allow_html=True,
        )

    r2c1, r2c2 = st.columns(2)
    with r2c1:
        st.markdown(
            kpi_card_html(
                f"TRABALHO 100% REMOTO ({edicao_ref})",
                f"{pct_rem_ref:.1f}%" if pd.notna(pct_rem_ref) else "N/D",
                "Sobre respondentes válidos",
                delta_rem_txt,
                delta_rem_cls,
                "⇄",
                "icon-amber",
            ),
            unsafe_allow_html=True,
        )
    with r2c2:
        st.markdown(
            kpi_card_html(
                f"USO DE IA GENERATIVA ({edicao_ref})",
                f"{pct_ia_ref:.1f}%" if pd.notna(pct_ia_ref) else "N/D",
                "A partir da edição 2023",
                delta_ia_txt,
                delta_ia_cls,
                "✦",
                "icon-teal",
            ),
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="panel-card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.75rem;">
                <span style="color:#F8FAFC; font-weight:700; font-size:1.05rem;">Resumo Executivo (2025/26)</span>
                <span style="color:#FACC15; font-size:0.82rem; font-weight:600;">4 pilares principais</span>
            </div>
            <ul style="color:#CBD5E1; margin:0; padding-left:1.2rem; line-height:1.75; font-size:0.93rem;">
                <li><strong>Onde está o mercado:</strong> Analista de Dados (27,4%), Engenheiro(a) de Dados (19,7%) e Cientista de Dados (19,4%) lideram em volume; o Sudeste concentra 64,9% dos profissionais.</li>
                <li><strong>Escada salarial clara:</strong> a mediana praticamente dobra nos primeiros degraus — Júnior (R$ 3.500) → Pleno (R$ 7.000) → Sênior (R$ 14.000) → Especialista/Gestor (R$ 18.000).</li>
                <li><strong>Descompasso no modelo de trabalho:</strong> o remoto caiu de 56,4% (2021) para 39,7% (2025/26), enquanto o presencial subiu para 20,8% — porém apenas 1,9% consideram o presencial ideal.</li>
                <li><strong>IA Generativa consolidada:</strong> uso geral saltou de 81,0% (2023) para 98,1% (2025/26), com ferramentas pagas pela empresa subindo de 6,4% para 42,4%.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_perfil(df_ref: pd.DataFrame, edicao_ref: str) -> None:
    st.markdown(
        '<div class="insight-card"><strong>Onde está o mercado (clique nas barras para filtrar):</strong> '
        "Analista de Dados, Engenheiro(a) de Dados e Cientista de Dados concentram a maior parte das vagas técnicas. "
        "Clique em qualquer barra de Cargo ou Região para filtrar os demais gráficos desta aba.</div>",
        unsafe_allow_html=True,
    )

    if df_ref.empty:
        st.warning("Nenhum registro encontrado para os filtros selecionados nessa edição.")
        return

    c1, c2 = st.columns([1.2, 1])
    with c1:
        cargos = df_ref["cargo_grupo"].dropna().value_counts(normalize=True).mul(100).reset_index()
        cargos.columns = ["cargo_grupo", "pct"]
        cargos = cargos.sort_values("pct", ascending=True)
        fig_cargo = px.bar(
            cargos,
            x="pct",
            y="cargo_grupo",
            orientation="h",
            text=cargos["pct"].map(lambda v: f"{v:.1f}%"),
            title=f"Distribuição por Grupo de Cargo ({edicao_ref})",
            labels={"pct": "% dos respondentes com cargo", "cargo_grupo": ""},
            color_discrete_sequence=["#10B981"],
        )
        fig_cargo.update_traces(textposition="outside")
        fig_cargo.update_layout(xaxis_range=[0, max(cargos["pct"].max() * 1.22, 10)], clickmode="event+select")
        sel_cargo = st.plotly_chart(
            style_plotly(fig_cargo, 385),
            use_container_width=True,
            key="chart_perfil_cargo",
            on_select="rerun",
            selection_mode=("points",),
        )

    cargo_click = None
    if sel_cargo and getattr(sel_cargo, "selection", None) and sel_cargo.selection.get("points"):
        cargo_click = sel_cargo.selection["points"][0].get("y")

    df_reg_src = df_ref[df_ref["cargo_grupo"] == cargo_click] if cargo_click else df_ref

    with c2:
        reg = df_reg_src["regiao"].dropna().value_counts(normalize=True).mul(100).reset_index()
        reg.columns = ["regiao", "pct"]
        reg_sorted = reg.sort_values("pct", ascending=True)
        fig_reg = px.bar(
            reg_sorted,
            x="pct",
            y="regiao",
            orientation="h",
            text=reg_sorted["pct"].map(lambda v: f"{v:.1f}%"),
            title=f"Distribuição Regional ({cargo_click or edicao_ref})",
            labels={"pct": "% dos respondentes", "regiao": ""},
            color_discrete_sequence=["#38BDF8"],
        )
        fig_reg.update_traces(textposition="outside")
        fig_reg.update_layout(xaxis_range=[0, max(reg_sorted["pct"].max() * 1.22, 10)], clickmode="event+select")
        sel_reg = st.plotly_chart(
            style_plotly(fig_reg, 385),
            use_container_width=True,
            key="chart_perfil_regiao",
            on_select="rerun",
            selection_mode=("points",),
        )

    reg_click = None
    if sel_reg and getattr(sel_reg, "selection", None) and sel_reg.selection.get("points"):
        reg_click = sel_reg.selection["points"][0].get("y")

    df_niv_src = df_reg_src[df_reg_src["regiao"] == reg_click] if reg_click else df_reg_src
    if cargo_click or reg_click:
        active_tags = " • ".join([t for t in [cargo_click, reg_click] if t])
        st.caption(f"Filtro cruzado ativo por clique: **{active_tags}** ({len(df_niv_src)} profissionais). Clique novamente na barra para limpar.")

    niv = (
        df_niv_src["nivel_carreira"]
        .dropna()
        .value_counts(normalize=True)
        .mul(100)
        .reindex(SENIORIDADE_ORDER)
        .dropna()
        .reset_index()
    )
    niv.columns = ["nivel_carreira", "pct"]
    if not niv.empty:
        fig_niv = px.bar(
            niv,
            x="nivel_carreira",
            y="pct",
            text=niv["pct"].map(lambda v: f"{v:.1f}%"),
            title=f"Composição por Senioridade / Nível ({cargo_click or reg_click or edicao_ref})",
            labels={"pct": "% da amostra", "nivel_carreira": ""},
            color="nivel_carreira",
            color_discrete_sequence=CHART_COLORS,
        )
        fig_niv.update_traces(textposition="outside", showlegend=False)
        fig_niv.update_layout(yaxis_range=[0, max(niv["pct"].max() * 1.22, 10)])
        st.plotly_chart(style_plotly(fig_niv, 340), use_container_width=True)


def render_salario(df_filt: pd.DataFrame, df_ref: pd.DataFrame, edicao_ref: str) -> None:
    st.markdown(
        '<div class="insight-card"><strong>Escada salarial clara:</strong> '
        "A mediana salarial praticamente dobra nos primeiros degraus de carreira "
        "(Júnior → Pleno → Sênior), com Engenharia de ML/IA e cargos de liderança no topo da remuneração.</div>",
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns(2)
    with c1:
        sal_niv = (
            df_ref.dropna(subset=["nivel_carreira", "salario_estimado"])
            .groupby("nivel_carreira")["salario_estimado"]
            .median()
            .reindex(SENIORIDADE_ORDER)
            .dropna()
            .reset_index()
        )
        if not sal_niv.empty:
            fig = px.bar(
                sal_niv,
                x="nivel_carreira",
                y="salario_estimado",
                text=sal_niv["salario_estimado"].map(format_brl),
                title=f"Mediana Salarial por Senioridade ({edicao_ref})",
                labels={"salario_estimado": "Mediana (R$/mês)", "nivel_carreira": ""},
                color_discrete_sequence=["#10B981"],
            )
            fig.update_traces(textposition="outside")
            fig.update_layout(yaxis_range=[0, sal_niv["salario_estimado"].max() * 1.24])
            st.plotly_chart(style_plotly(fig, 365), use_container_width=True)

    with c2:
        sal_cargo = (
            df_ref.dropna(subset=["cargo_grupo", "salario_estimado"])
            .groupby("cargo_grupo")["salario_estimado"]
            .median()
            .sort_values(ascending=True)
            .reset_index()
        )
        if not sal_cargo.empty:
            fig = px.bar(
                sal_cargo,
                x="salario_estimado",
                y="cargo_grupo",
                orientation="h",
                text=sal_cargo["salario_estimado"].map(format_brl),
                title=f"Mediana Salarial por Grupo de Cargo ({edicao_ref})",
                labels={"salario_estimado": "Mediana (R$/mês)", "cargo_grupo": ""},
                color_discrete_sequence=["#38BDF8"],
            )
            fig.update_traces(textposition="outside")
            fig.update_layout(xaxis_range=[0, sal_cargo["salario_estimado"].max() * 1.32], margin=dict(l=12, r=44, t=48, b=24))
            st.plotly_chart(style_plotly(fig, 365), use_container_width=True)

    # Animated Plotly bar chart across editions
    anim_df = (
        df_filt[df_filt["edicao"].isin(EDICAO_ORDER[1:])]
        .dropna(subset=["nivel_carreira", "salario_estimado"])
        .groupby(["edicao", "nivel_carreira"])["salario_estimado"]
        .median()
        .reset_index()
    )
    if not anim_df.empty:
        anim_df["edicao"] = pd.Categorical(anim_df["edicao"], categories=EDICAO_ORDER[1:], ordered=True)
        anim_df = anim_df.sort_values(["edicao", "nivel_carreira"])
        anim_df["edicao_str"] = anim_df["edicao"].astype(str)
        max_sal = anim_df["salario_estimado"].max() * 1.25
        fig_anim = px.bar(
            anim_df,
            x="nivel_carreira",
            y="salario_estimado",
            color="nivel_carreira",
            animation_frame="edicao_str",
            animation_group="nivel_carreira",
            text=anim_df["salario_estimado"].map(format_brl),
            category_orders={"nivel_carreira": SENIORIDADE_ORDER},
            color_discrete_sequence=CHART_COLORS,
            range_y=[0, max_sal],
            title="▶ Evolução Animada da Mediana Salarial por Senioridade (clique em Play)",
            labels={"nivel_carreira": "", "salario_estimado": "Mediana (R$/mês)", "edicao_str": "Edição"},
        )
        fig_anim.update_traces(textposition="outside", showlegend=False)
        st.plotly_chart(style_plotly(fig_anim, 410), use_container_width=True)

    # Interactive Heatmap: Cargo x Senioridade
    heat_src = df_ref.dropna(subset=["cargo_grupo", "nivel_carreira", "salario_estimado"])
    if not heat_src.empty:
        piv_med = heat_src.pivot_table(
            index="cargo_grupo", columns="nivel_carreira", values="salario_estimado", aggfunc="median"
        )
        piv_cnt = heat_src.pivot_table(
            index="cargo_grupo", columns="nivel_carreira", values="salario_estimado", aggfunc="count"
        ).fillna(0).astype(int)
        cols_order = [n for n in SENIORIDADE_ORDER if n in piv_med.columns]
        piv_med = piv_med.reindex(columns=cols_order)
        piv_cnt = piv_cnt.reindex(index=piv_med.index, columns=cols_order).fillna(0).astype(int)

        text_grid = [
            [
                f"{format_brl(piv_med.iloc[r, c])}" if pd.notna(piv_med.iloc[r, c]) else "—"
                for c in range(len(piv_med.columns))
            ]
            for r in range(len(piv_med.index))
        ]
        hover_grid = [
            [
                f"<b>{piv_med.index[r]} • {piv_med.columns[c]}</b><br>Mediana: {format_brl(piv_med.iloc[r, c])}<br>Amostra: {piv_cnt.iloc[r, c]} prof."
                if pd.notna(piv_med.iloc[r, c])
                else f"<b>{piv_med.index[r]} • {piv_med.columns[c]}</b><br>Sem amostra"
                for c in range(len(piv_med.columns))
            ]
            for r in range(len(piv_med.index))
        ]
        fig_heat = go.Figure(
            data=go.Heatmap(
                z=piv_med.values,
                x=list(piv_med.columns),
                y=list(piv_med.index),
                text=text_grid,
                texttemplate="%{text}",
                hovertext=hover_grid,
                hoverinfo="text",
                colorscale=[[0.0, "#0C1D36"], [0.4, "#0F4C81"], [0.75, "#10B981"], [1.0, "#FACC15"]],
                colorbar=dict(title="Mediana (R$)"),
            )
        )
        fig_heat.update_layout(title=f"Mapa de Calor Salarial: Cargo × Senioridade ({edicao_ref})")
        st.plotly_chart(style_plotly(fig_heat, 430), use_container_width=True)


def render_modelo(df_filt: pd.DataFrame, df_ref: pd.DataFrame, edicao_ref: str) -> None:
    st.markdown(
        '<div class="insight-card"><strong>Descompasso entre oferta e preferência:</strong> '
        "Enquanto o trabalho 100% remoto recuou desde 2021 e o presencial cresceu, "
        "a grande maioria dos profissionais continua preferindo os formatos <strong>Híbrido flexível</strong> ou <strong>Remoto</strong>.</div>",
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns(2)
    with c1:
        mod_hist = df_filt[df_filt["edicao"].isin(EDICAO_ORDER[1:])].dropna(subset=["modelo_atual"])
        if not mod_hist.empty:
            tab = pd.crosstab(mod_hist["edicao"], mod_hist["modelo_atual"], normalize="index").mul(100).reset_index()
            melted = tab.melt(id_vars="edicao", var_name="modelo", value_name="pct")
            fig = px.line(
                melted,
                x="edicao",
                y="pct",
                color="modelo",
                markers=True,
                color_discrete_sequence=CHART_COLORS,
                category_orders={"edicao": EDICAO_ORDER[1:], "modelo": MODELO_ORDER},
                title="Evolução do Modelo de Trabalho Atual (2021 – 2025/26)",
                labels={"edicao": "Edição", "pct": "% dos profissionais", "modelo": "Modelo"},
            )
            st.plotly_chart(style_plotly(fig, 380), use_container_width=True)

    with c2:
        atual = df_ref["modelo_atual"].dropna().value_counts(normalize=True).mul(100)
        ideal = df_ref["modelo_ideal"].dropna().value_counts(normalize=True).mul(100)
        if not atual.empty or not ideal.empty:
            comp = pd.DataFrame({"Atual": atual, "Ideal": ideal}).reindex(MODELO_ORDER).fillna(0).reset_index()
            comp = comp.rename(columns={"index": "Modelo"})
            comp_m = comp.melt(id_vars="Modelo", var_name="Tipo", value_name="pct")
            fig2 = px.bar(
                comp_m,
                x="Modelo",
                y="pct",
                color="Tipo",
                barmode="group",
                text=comp_m["pct"].map(lambda v: f"{v:.1f}%"),
                title=f"Modelo Atual vs. Modelo Ideal ({edicao_ref})",
                labels={"pct": "% dos respondentes", "Modelo": ""},
                color_discrete_map={"Atual": "#64748B", "Ideal": "#10B981"},
            )
            fig2.update_traces(textposition="outside")
            fig2.update_layout(yaxis_range=[0, max(comp_m["pct"].max() * 1.22, 10)])
            st.plotly_chart(style_plotly(fig2, 380), use_container_width=True)

    # Animated Atual vs Ideal over time
    rows = []
    for ed in EDICAO_ORDER[1:]:
        sub = df_filt[df_filt["edicao"] == ed]
        at_s = sub["modelo_atual"].dropna().value_counts(normalize=True).mul(100)
        id_s = sub["modelo_ideal"].dropna().value_counts(normalize=True).mul(100)
        for m in MODELO_ORDER:
            rows.append({"Edição": ed, "Modelo": m, "Tipo": "Atual", "pct": float(at_s.get(m, 0.0))})
            rows.append({"Edição": ed, "Modelo": m, "Tipo": "Ideal", "pct": float(id_s.get(m, 0.0))})
    anim_mod = pd.DataFrame(rows)
    if not anim_mod.empty and anim_mod["pct"].sum() > 0:
        fig_anim_m = px.bar(
            anim_mod,
            x="Modelo",
            y="pct",
            color="Tipo",
            barmode="group",
            animation_frame="Edição",
            text=anim_mod["pct"].map(lambda v: f"{v:.1f}%"),
            range_y=[0, 72],
            color_discrete_map={"Atual": "#64748B", "Ideal": "#10B981"},
            title="▶ Evolução Animada: Modelo Atual vs. Ideal (2021 – 2025/26)",
            labels={"pct": "% dos respondentes", "Modelo": ""},
        )
        fig_anim_m.update_traces(textposition="outside")
        st.plotly_chart(style_plotly(fig_anim_m, 400), use_container_width=True)


def render_carreira(df_filt: pd.DataFrame, df_ref: pd.DataFrame, edicao_ref: str) -> None:
    st.markdown(
        '<div class="insight-card"><strong>Porta de entrada e IA Generativa:</strong> '
        "A maioria dos profissionais Júnior possui até 2 anos de experiência na área e está na graduação ou recém-formada. "
        "Ao mesmo tempo, a IA Generativa consolidou-se como padrão diário, com forte avanço de licenças pagas pelas empresas.</div>",
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns(2)
    with c1:
        exp_df = df_ref.dropna(subset=["nivel_carreira", "experiencia_grupo"])
        if not exp_df.empty:
            tab_exp = pd.crosstab(exp_df["nivel_carreira"], exp_df["experiencia_grupo"], normalize="index").mul(100)
            tab_exp = tab_exp.reindex(
                index=[n for n in SENIORIDADE_ORDER if n in tab_exp.index],
                columns=[e for e in EXP_ORDER if e in tab_exp.columns],
            ).fillna(0)
            fig_exp = px.bar(
                tab_exp.reset_index().melt(id_vars="nivel_carreira", var_name="Experiência", value_name="pct"),
                x="nivel_carreira",
                y="pct",
                color="Experiência",
                color_discrete_sequence=CHART_COLORS,
                title=f"Tempo de Experiência por Senioridade ({edicao_ref})",
                labels={"pct": "%", "nivel_carreira": ""},
            )
            st.plotly_chart(style_plotly(fig_exp, 365), use_container_width=True)

    with c2:
        form_df = df_ref[df_ref["formacao_nivel"].isin(FORMACAO_ORDER)].dropna(subset=["nivel_carreira"])
        if not form_df.empty:
            tab_form = pd.crosstab(form_df["nivel_carreira"], form_df["formacao_nivel"], normalize="index").mul(100)
            tab_form = tab_form.reindex(
                index=[n for n in SENIORIDADE_ORDER if n in tab_form.index],
                columns=[f for f in FORMACAO_ORDER if f in tab_form.columns],
            ).fillna(0)
            fig_form = px.bar(
                tab_form.reset_index().melt(id_vars="nivel_carreira", var_name="Formação", value_name="pct"),
                x="nivel_carreira",
                y="pct",
                color="Formação",
                color_discrete_sequence=CHART_COLORS,
                title=f"Formação Acadêmica por Senioridade ({edicao_ref})",
                labels={"pct": "%", "nivel_carreira": ""},
            )
            st.plotly_chart(style_plotly(fig_form, 365), use_container_width=True)

    ia_edicoes = ["2023", "2024-2025", "2025-2026"]
    ia_df = df_filt[df_filt["edicao"].isin(ia_edicoes) & df_filt["usa_ia_generativa"].notna()].copy()
    if not ia_df.empty:
        rows = []
        for ed, grp in ia_df.groupby("edicao"):
            rows.append({"edicao": ed, "Indicador": "Usa IA Generativa (Geral)", "pct": grp["usa_ia_generativa"].eq("Sim").mean() * 100})
            rows.append({"edicao": ed, "Indicador": "Apenas gratuita", "pct": grp["ia_apenas_gratuita"].eq(True).mean() * 100})
            rows.append({"edicao": ed, "Indicador": "Paga pela empresa", "pct": grp["ia_paga_empresa"].eq(True).mean() * 100})
            rows.append({"edicao": ed, "Indicador": "Copilot / IA para código", "pct": grp["ia_codigo_copilot"].eq(True).mean() * 100})
        ia_plot = pd.DataFrame(rows)
        fig_ia = px.bar(
            ia_plot,
            x="edicao",
            y="pct",
            color="Indicador",
            barmode="group",
            color_discrete_sequence=CHART_COLORS,
            category_orders={"edicao": ia_edicoes},
            text=ia_plot["pct"].map(lambda v: f"{v:.1f}%"),
            title="Adoção de IA Generativa no Mercado de Dados (2023 – 2025/26)",
            labels={"edicao": "Edição", "pct": "% dos respondentes do bloco de IA"},
        )
        fig_ia.update_traces(textposition="outside")
        fig_ia.update_layout(yaxis_range=[0, 114])
        st.plotly_chart(style_plotly(fig_ia, 385), use_container_width=True)


def _filter_profile(base: pd.DataFrame, cargo: str, nivel: str, regiao: str, modelo: str) -> pd.DataFrame:
    out = base.copy()
    if cargo != "Todos":
        out = out[out["cargo_grupo"] == cargo]
    if nivel != "Todos":
        out = out[out["nivel_carreira"] == nivel]
    if regiao != "Todas":
        out = out[out["regiao"] == regiao]
    if modelo != "Todos":
        out = out[out["modelo_atual"] == modelo]
    return out


def render_simulador(df: pd.DataFrame, edicao_ref: str) -> None:
    st.markdown(
        '<div class="insight-card"><strong>Comparador de Perfis ("Perfil A vs. Perfil B"):</strong> '
        f"Compare dois perfis profissionais lado a lado na edição <strong>{edicao_ref}</strong> para enxergar saltos salariais, dispersão e adoção de IA.</div>",
        unsafe_allow_html=True,
    )

    base = df[(df["edicao"] == edicao_ref) & (df["ativo_no_mercado"] == True)].copy()
    if base.empty:
        st.warning("Sem dados ativos para simulação nessa edição.")
        return

    cargos_opt = ["Todos"] + sorted(base["cargo_grupo"].dropna().unique().tolist())
    niveis_opt = ["Todos"] + [n for n in SENIORIDADE_ORDER if n in base["nivel_carreira"].dropna().unique()]
    regioes_opt = ["Todas"] + [r for r in ["Sudeste", "Sul", "Nordeste", "Centro-Oeste", "Norte"] if r in base["regiao"].dropna().unique()]
    modelos_opt = ["Todos"] + [m for m in MODELO_ORDER if m in base["modelo_atual"].dropna().unique()]

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown('<span class="delta-badge delta-up">● Perfil A (Verde)</span>', unsafe_allow_html=True)
        a1, a2 = st.columns(2)
        cargo_a = a1.selectbox("Cargo A", cargos_opt, index=cargos_opt.index("Analista de Dados") if "Analista de Dados" in cargos_opt else 0)
        nivel_a = a2.selectbox("Nível A", niveis_opt, index=niveis_opt.index("Pleno") if "Pleno" in niveis_opt else 0)
        a3, a4 = st.columns(2)
        reg_a = a3.selectbox("Região A", regioes_opt, index=0)
        mod_a = a4.selectbox("Modelo A", modelos_opt, index=0)

    with col_b:
        st.markdown('<span class="delta-badge" style="background:rgba(56,189,248,0.14);color:#38BDF8;border:1px solid rgba(56,189,248,0.28);">● Perfil B (Azul)</span>', unsafe_allow_html=True)
        b1, b2 = st.columns(2)
        cargo_b = b1.selectbox("Cargo B", cargos_opt, index=cargos_opt.index("Engenheiro(a) de Dados") if "Engenheiro(a) de Dados" in cargos_opt else 0)
        nivel_b = b2.selectbox("Nível B", niveis_opt, index=niveis_opt.index("Sênior") if "Sênior" in niveis_opt else 0)
        b3, b4 = st.columns(2)
        reg_b = b3.selectbox("Região B", regioes_opt, index=0)
        mod_b = b4.selectbox("Modelo B", modelos_opt, index=0)

    df_a = _filter_profile(base, cargo_a, nivel_a, reg_a, mod_a)
    df_b = _filter_profile(base, cargo_b, nivel_b, reg_b, mod_b)

    med_a = df_a["salario_estimado"].median() if not df_a.empty else float("nan")
    med_b = df_b["salario_estimado"].median() if not df_b.empty else float("nan")
    ia_a = df_a["usa_ia_generativa"].dropna().eq("Sim").mean() * 100 if df_a["usa_ia_generativa"].notna().any() else float("nan")
    ia_b = df_b["usa_ia_generativa"].dropna().eq("Sim").mean() * 100 if df_b["usa_ia_generativa"].notna().any() else float("nan")

    if pd.notna(med_a) and pd.notna(med_b) and med_a > 0:
        diff_abs = med_b - med_a
        diff_pct = (diff_abs / med_a) * 100
        diff_txt = f"{'+' if diff_pct >= 0 else ''}{diff_pct:.1f}% (B vs A)"
        diff_cls = "delta-up" if diff_abs > 0 else ("delta-down" if diff_abs < 0 else "delta-flat")
        diff_val = f"{'+' if diff_abs >= 0 else ''}{format_brl(diff_abs)}"
    else:
        diff_val, diff_txt, diff_cls = "—", "Sem comparação", "delta-flat"

    k1, k2, k3 = st.columns(3)
    with k1:
        st.markdown(
            kpi_card_html(
                "MEDIANA PERFIL A",
                format_brl(med_a),
                f"{len(df_a):,} profissionais".replace(",", "."),
                f"IA: {ia_a:.1f}%" if pd.notna(ia_a) else "IA: N/D",
                "delta-up",
                "A",
                "icon-green",
            ),
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            kpi_card_html(
                "MEDIANA PERFIL B",
                format_brl(med_b),
                f"{len(df_b):,} profissionais".replace(",", "."),
                f"IA: {ia_b:.1f}%" if pd.notna(ia_b) else "IA: N/D",
                "delta-flat",
                "B",
                "icon-blue",
            ),
            unsafe_allow_html=True,
        )
    with k3:
        st.markdown(
            kpi_card_html(
                "DIFERENÇA (B vs A)",
                diff_val,
                "Ganho/diferença mensal estimada",
                diff_txt,
                diff_cls,
                "⇄",
                "icon-amber",
            ),
            unsafe_allow_html=True,
        )

    parts = []
    if not df_a.empty:
        s_a = df_a[["salario_estimado"]].dropna().copy()
        s_a["Perfil"] = f"Perfil A ({cargo_a} • {nivel_a})"
        parts.append(s_a)
    if not df_b.empty:
        s_b = df_b[["salario_estimado"]].dropna().copy()
        s_b["Perfil"] = f"Perfil B ({cargo_b} • {nivel_b})"
        parts.append(s_b)

    if parts:
        comp_hist = pd.concat(parts, ignore_index=True)
        fig_dist = px.histogram(
            comp_hist,
            x="salario_estimado",
            color="Perfil",
            barmode="overlay",
            opacity=0.62,
            nbins=16,
            color_discrete_sequence=["#10B981", "#38BDF8"],
            title="Distribuição Salarial Comparada: Perfil A vs. Perfil B",
            labels={"salario_estimado": "Salário mensal estimado (R$)", "count": "Profissionais"},
        )
        if pd.notna(med_a):
            fig_dist.add_vline(x=med_a, line_dash="dash", line_color="#10B981")
            fig_dist.add_annotation(x=med_a, y=1.02, yref="paper", text=f"Mediana A: {format_brl(med_a)}", showarrow=False, font=dict(color="#10B981", size=12), yanchor="bottom")
        if pd.notna(med_b):
            fig_dist.add_vline(x=med_b, line_dash="dot", line_color="#38BDF8")
            fig_dist.add_annotation(x=med_b, y=0.88, yref="paper", text=f"Mediana B: {format_brl(med_b)}", showarrow=False, font=dict(color="#38BDF8", size=12), bgcolor="rgba(6, 17, 33, 0.78)", yanchor="bottom")
        st.plotly_chart(style_plotly(fig_dist, 390), use_container_width=True)
    else:
        st.info("Nenhum profissional encontrado para os perfis selecionados.")


def render_metodologia() -> None:
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            """
            <div class="panel-card">
                <h3 style="color:#F8FAFC; margin-top:0;">Metodologia e Limpeza de Dados</h3>
                <p style="color:#94A3B8; font-size:0.9rem;">
                    Auditoria e preparação documentadas em <code>notebooks/01_exploracao_e_limpeza.ipynb</code>:
                </p>
                <ol style="color:#CBD5E1; font-size:0.92rem; line-height:1.7; padding-left:1.2rem;">
                    <li><strong>Separação raw vs. processed:</strong> dados brutos em <code>data/raw/</code> permanecem intactos; análise parte de <code>state_of_data_limpo.csv</code> (22.686 linhas × 35 colunas).</li>
                    <li><strong>Preservação de linhas idênticas sem ID:</strong> 862 registros exatamente iguais foram mantidos para não distorcer a amostra anônima.</li>
                    <li><strong>Faixas salariais abertas (inf):</strong> 383 respostas superiores receberam piso <code>sal_min</code> em <code>salario_estimado</code> combinado ao uso da mediana.</li>
                    <li><strong>Histórico de perguntas:</strong> <code>modelo_atual</code> inicia em 2021 e <code>uso_ia_generativa</code> em 2023.</li>
                    <li><strong>Engenharia de variáveis de IA:</strong> 40 combinações convertidas em flags objetivas.</li>
                </ol>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="panel-card">
                <h3 style="color:#F8FAFC; margin-top:0;">Recomendações Práticas para Iniciantes</h3>
                <ol style="color:#CBD5E1; font-size:0.92rem; line-height:1.7; padding-left:1.2rem;">
                    <li><strong>Mire nas portas de entrada com maior volume:</strong> Analista de Dados e Analista de BI concentram grande parte das oportunidades iniciais.</li>
                    <li><strong>Construa base técnica antes da pós-graduação:</strong> portfólio prático com projetos reais pesa mais na primeira vaga.</li>
                    <li><strong>Adote IA Generativa com senso crítico:</strong> usar assistentes para acelerar SQL, Python e documentação já é requisito básico.</li>
                    <li><strong>Prepare-se para colaboração assíncrona:</strong> cerca de 60% seguem em modelos remotos ou híbridos flexíveis.</li>
                </ol>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with st.expander("Galeria dos 6 gráficos originais do projeto (outputs/figures)"):
        figs = sorted(FIGURES_DIR.glob("*.png"))
        for idx in range(0, len(figs), 2):
            cols = st.columns(2)
            for j, fig_path in enumerate(figs[idx : idx + 2]):
                cols[j].image(str(fig_path), caption=fig_path.name, use_container_width=True)


def main() -> None:
    inject_custom_css()
    df = load_data()
    edicao_preview = st.session_state.get("edicao_preview", "2025-2026")
    render_topbar(edicao_preview)
    df_filt, df_ref, df_comp, edicao_ref, edicao_comp = apply_filters(df)
    st.session_state.edicao_preview = edicao_ref

    tabs = st.tabs([label for _, label in NAV_ITEMS])
    with tabs[0]:
        render_painel(df_filt, df_ref, df_comp, edicao_ref, edicao_comp)
    with tabs[1]:
        render_perfil(df_ref, edicao_ref)
    with tabs[2]:
        render_salario(df_filt, df_ref, edicao_ref)
    with tabs[3]:
        render_modelo(df_filt, df_ref, edicao_ref)
    with tabs[4]:
        render_carreira(df_filt, df_ref, edicao_ref)
    with tabs[5]:
        render_simulador(df, edicao_ref)
    with tabs[6]:
        render_metodologia()


if __name__ == "__main__":
    main()
