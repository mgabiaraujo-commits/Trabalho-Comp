#Command: streamlit run /Users/ejgmg/Documents/Python/Installing_Jupyter/Dashboard/dash.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


st.set_page_config(
    page_title="Trabalho Final",  
    page_icon=":bar_chart:",  
    layout="wide", 
)

st.title("Análise Macroeconômica")

st.write("""    Nesse trabalho, foi analisado o comportamento macroeconômico dos países **Estados Unidos, Reino Unido, Japão e Portugal** frente a crises economicas no século XX.
    Para essa análise foi utilizado o dataset macrofinanceiro desenvolvido por estudiosos da Universidade de Chicago disponível abaixo.""")

data = pd.read_excel("JSTdatasetR6.xlsx")

st.write(data) 

st.link_button("Referência", "https://www.macrohistory.net/app/download/9834512469/JSTdatasetR6.dta?t=1720600177", icon_position="right")

st.subheader("Processamento de dados")
st.write("""Dessa tabela inicial, foi isolado as linhas que se referem aos países examinados e as seguintes colunas:\n    
• year: Indica o ano ao qual se refere as linhas de dados.  
• country: Indica o país ao qual se refere os dados da linha.  
• gdp: PIB nominal do país em bilhões de dólares (USD).  
• rgdpbarro: PIB real per capita em bilhões de dólares (USD).  
• rconsbarro: Consumo real per capita em bilhões de dólares (USD).  
• iy: porcentagem do investimento com relação ao PIB.  
• unemp: desemprego.  
• exports: exportações em bilhões de dólares (USD).  
• imports: importações em bilhões de dólares (USD).  
• expliq: coluna criada para facilitar análise. Consiste em exportações - importações em bilhoes de dólares (USD).  
• crisisJST: 0-1 dummy que registra os anos que teve crise financeira sistemica.""")

data["expliq"] = data["exports"] - data["imports"]


###Convertendo moeda

#UK
mask = data["country"] == "UK"

data.loc[mask, "gdp"] = (data.loc[mask, "gdp"])/ data.loc[mask, "xrusd"]
data.loc[mask, "expliq"] = (data.loc[mask, "expliq"])/ data.loc[mask, "xrusd"]

#Japan
mask = data["country"] == "Japan"

data.loc[mask, "gdp"] = (data.loc[mask, "gdp"] * 10 ** (3)) / data.loc[mask, "xrusd"]
data.loc[mask, "expliq"] = (data.loc[mask, "expliq"] * 10 ** (3)) / data.loc[mask, "xrusd"]

#Portugal
mask = data["country"] == "Portugal"

data.loc[mask, "gdp"] = (data.loc[mask, "gdp"] * 10 ** (-3)) / data.loc[mask, "xrusd"]
data.loc[mask, "expliq"] = (data.loc[mask, "expliq"] * 10 ** (-3)) / data.loc[mask, "xrusd"]


moddata = data.loc[(data["country"].isin(["USA", "UK", "Japan", "Portugal"])), ["year", "country",  "gdp", "rgdpbarro", "rconsbarro", "iy", "unemp", "exports", "imports", "expliq", "crisisJST"]]
st.write(moddata)

st.subheader("Resultados Gerais")





st.write(
    "Média, mediana e faixa de ±1 erro padrão (SE) nos anos relativos ao início da crise (t0 = ano da crise)."
)

df = moddata.copy()
df["year"] = pd.to_numeric(df["year"], errors="coerce")
df = df.dropna(subset=["country", "year"]).sort_values(["country", "year"])

metrics = ["rgdpbarro", "rconsbarro", "iy", "gdp", "unemp", "expliq"]
for col in metrics + ["crisisJST"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Opcional: filtrar por país (ex.: "USA") ou manter todos os países
escopo = st.radio(
    "Escopo das crises:",
    ["Estados Unidos (USA)", "Todos os países"],
    horizontal=True,
    key="escopo_trajetoria_media",
)

if escopo == "Estados Unidos (USA)":
    df = df.loc[df["country"] == "USA"].copy()

events = df.loc[df["crisisJST"] > 0, ["country", "year"]].rename(
    columns={"year": "crisis_year"}
)
events = events.assign(event_id=lambda x: np.arange(len(x)))

event_df = df.merge(events, on="country", how="inner")
event_df["h"] = event_df["year"] - event_df["crisis_year"]
event_df = event_df.loc[event_df["h"].between(-1, 5)].copy()

if event_df.empty:
    st.warning("Não há eventos de crise suficientes para montar a trajetória.")
else:
    baselines = (
        event_df.loc[event_df["h"] == -1, ["event_id"] + metrics]
        .set_index("event_id")
        .rename(columns={c: f"{c}_base" for c in metrics})
    )
    event_df = event_df.join(baselines, on="event_id")

    # Variação percentual acumulada em relação a t-1
    for col in ["rgdpbarro", "rconsbarro", "gdp"]:
        base = event_df[f"{col}_base"]
        valid = base.notna() & (base != 0) & event_df[col].notna()
        event_df[f"{col}_chg"] = np.where(
            valid, 100.0 * (event_df[col] - base) / base, np.nan
        )

    # Variação em pontos percentuais (pp) para razões/taxas
    iy_valid = event_df["iy"].notna() & event_df["iy_base"].notna()
    event_df["iy_chg"] = np.where(
        iy_valid, 100.0 * (event_df["iy"] - event_df["iy_base"]), np.nan
    )

    unemp_valid = event_df["unemp"].notna() & event_df["unemp_base"].notna()
    event_df["unemp_chg"] = np.where(
        unemp_valid, event_df["unemp"] - event_df["unemp_base"], np.nan
    )

    # Diferença absoluta em relação a t-1 para exportação líquida (expliq)
    expliq_valid = event_df["expliq"].notna() & event_df["expliq_base"].notna()
    event_df["expliq_chg"] = np.where(
        expliq_valid, event_df["expliq"] - event_df["expliq_base"], np.nan
    )

    plot_specs = [
        (
            "rgdpbarro_chg",
            "Efeito sobre o PIB per capita",
            "Variação % acumulada vs. t-1",
        ),
        (
            "rconsbarro_chg",
            "Efeito sobre o Consumo",
            "Variação % acumulada vs. t-1",
        ),
        (
            "iy_chg",
            "Efeito sobre o Investimento",
            "Variação vs. t-1 (p.p.)",
        ),
        (
            "gdp_chg",
            "Efeito sobre o PIB nominal",
            "Variação % acumulada vs. t-1",
        ),
        (
            "unemp_chg",
            "Efeito sobre o desemprego",
            "Variação vs. t-1 (p.p.)",
        ),
        (
            "expliq_chg",
            "Efeitos sobre a Exportação Líquida",
            "Diferença vs. t-1 (nível)",
        ),
    ]

    fig, axes = plt.subplots(3, 2, figsize=(12, 11), sharex=True)
    axes = axes.flatten()

    for ax, (chg_col, title, ylabel) in zip(axes, plot_specs):
        grp = event_df.groupby("h")[chg_col]
        stats = grp.agg(
            mean="mean",
            median="median",
            std="std",
            count="count",
        ).reindex(range(-1, 6))

        stats["se"] = stats["std"] / np.sqrt(stats["count"].clip(lower=1))
        horizons = stats.index.to_numpy()

        ax.fill_between(
            horizons,
            stats["mean"] - stats["se"],
            stats["mean"] + stats["se"],
            alpha=0.2,
            label="±1 SE",
        )
        ax.plot(horizons, stats["mean"], marker="o", linewidth=2, label="Média")
        ax.plot(
            horizons,
            stats["median"],
            marker="s",
            linestyle="--",
            linewidth=1.5,
            label="Mediana",
        )
        ax.axhline(0, color="black", linestyle=":", linewidth=1)
        ax.axvline(0, color="gray", linestyle="--", linewidth=0.9, alpha=0.7)

        ax.set_title(title)
        ax.set_ylabel(ylabel)
        ax.set_xticks(range(-1, 6))
        ax.set_xticklabels([f"t{h:+d}" if h != 0 else "t0" for h in range(-1, 6)])
        ax.grid(True, alpha=0.25)

    axes[0].legend(loc="best")
    for ax in axes[4:]:
        ax.set_xlabel("Anos relativos à crise (t0 = ano da crise)")

    fig.suptitle(
        "Trajetórias Pós-Crise em Relação ao Ano Pré-Crise (t-1)",
        fontsize=14,
        y=0.98,
    )
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

st.write("""Resultados Notáveis:
A componente de investimento (iy) sofre quedas mais prolongadas do que o consumo real per capita (rconsbarro).
PIB real per capita:
A banda de ±1 SE mantém-se relativamente estreita, confirmando uma trajectória mais contida e homogénea do PIB real per capita.

**Consumo real per capita**:  
Em comparação com o investimento, o consumo real per capita mostra maior estabilidade direccional ao longo de toda a janela.

**Investimento**:  
É a variável com recuo mais persistente em pontos percentuais, ilustrando o adiamento prolongado do investimento após crises.  

**PIB nominal**:  
A diferença crescente entre média e mediana aponta para assimetria à direita e episódios com forte expansão nominal no médio prazo.  

**Desemprego**:  
Sobe de forma marcada após o choque, atingindo o pico médio por volta de t+3 (cerca de 5,3 pp, com a mediana a rondar 4,2 pp–4,3 pp entre t+3 e t+4) e aliviando parcialmente em t+5 (média perto de 4,4 pp e mediana abaixo de 3 pp).

**Exportações Líquidas**:  
A mediana permanece praticamente junto a 0 ao longo de todo o horizonte, enquanto a média apresenta um salto expressivo em t+2 (acima de 12 unidades, com banda de ±1 SE a atingir quase 30) e mantém-se positiva até t+5 (cerca de 8 unidades).
Esse contraste forte entre média e mediana evidencia que poucos episódios com grandes variações positivas puxam a média para cima.""")