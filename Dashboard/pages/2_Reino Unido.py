import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from Análise_Macroeconômica import moddata

st.title("Reino Unido")
st.write("Seguem os dados da tabela referentes exclusivamente aos Estados Unidos.")
uk = moddata.loc[(moddata["country"] == "UK")]
pais = uk
st.write(uk)

st.write("Abaixo podemos ver o crescimento do PIB com relação ao tempo sobreposto aos períodos de crise.")

#Começa gráfico
crises = uk.loc[uk["crisisJST"] > 0]

fig, ax = plt.subplots(figsize=(10, 5))
ax.set_title("PIB Reino Unido")
ax.plot(uk["year"], uk["gdp"])
ax.scatter(
    crises["year"], crises["gdp"], color="red", zorder=5, label="crise"
)
ax.set_xlabel("Ano")
ax.set_ylabel("PIB")
ax.legend()
fig.tight_layout()

st.pyplot(fig)
#Fim gráfico



def achar_crise(pais):
    x = pais.loc[(pais["crisisJST"] > 0), ["year"]]
    return pd.unique(x["year"]).tolist()

st.subheader("Crise a crise")
st.write('Nessa seção vamos analisar os impactos das crises nos principais indicadores macroecoômicos')
crise = st.selectbox(
    "Escolha a crise:",
    achar_crise(pais),
    index=0,
    placeholder="Selecione...",
    key="selectbox_crise_usa",
)

def grafico_sem_dados(titulo):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.set_title(titulo)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.text(
        0.5,
        0.5,
        "Dados Insuficientes",
        ha="center",
        va="center",
        fontsize=12,
        color="#666666",
        transform=ax.transAxes,
    )
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


#t+5 anos
anos = pais.loc[(pais["year"] >= crise-2) & (pais["year"]<crise+5)]
ponto_crise = anos.loc[anos["year"] == crise]


#inicio graficos crises
col1, col2 = st.columns(2)

with col1:
    # investimento
    dados = anos.loc[anos["iy"].notna(), ["year", "iy"]]
    if len(dados) < 2:
        grafico_sem_dados("Efeito sobre o Investimento")
    else:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        ax.set_title("Efeito sobre o Investimento")
        ax.plot(anos["year"], anos["iy"], marker="o")
        ax.scatter(
            ponto_crise["year"], ponto_crise["iy"], color="red", zorder=5, label="ano da crise"
        )
        ax.set_xlabel("Ano")
        ax.set_ylabel("Investimento")
        ax.legend()
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

# desemprego 
with col2:
    dados = anos.loc[anos["unemp"].notna(), ["year", "unemp"]]
    if len(dados) < 2:
        grafico_sem_dados("Efeito sobre o Desemprego")
    else:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        ax.set_title("Efeito sobre o desemprego")
        ax.plot(anos["year"], anos["unemp"], marker="o")
        ax.scatter(
                ponto_crise["year"], ponto_crise["unemp"], color="red", zorder=5, label="ano da crise"
            )
        ax.set_xlabel("Ano")
        ax.set_ylabel("Desemprego")
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

# expliq 
with col1:
    dados = anos.loc[anos["expliq"].notna(), ["year", "expliq"]]
    if len(dados) < 2:
        grafico_sem_dados("Efeito sobre a Exportação Líquida")
    else:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        ax.set_title("Efeitos sobre a Exportação Líquida")
        ax.plot(anos["year"], anos["expliq"], marker="o")
        ax.scatter(
                ponto_crise["year"], ponto_crise["expliq"], color="red", zorder=5, label="ano da crise"
            )
        ax.axhline(0, color="gray", linestyle="--", linewidth=1)
        ax.set_xlabel("Ano")
        ax.set_ylabel("Exportação Líquida")
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

# consumo 
with col2:
    dados = anos.loc[anos["rconsbarro"].notna(), ["year", "rconsbarro"]]
    if len(dados) < 2:
        grafico_sem_dados("Efeito sobre o Consumo")
    else:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        ax.set_title("Efeitos sobre o Consumo")
        ax.plot(anos["year"], anos["rconsbarro"], marker="o")
        ax.scatter(
                ponto_crise["year"], ponto_crise["rconsbarro"], color="red", zorder=5, label="ano da crise"
            )
        ax.set_xlabel("Ano")
        ax.set_ylabel("Consumo")
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

# pib
with col1:
    dados = anos.loc[anos["gdp"].notna(), ["year", "gdp"]]
    if len(dados) < 2:
        grafico_sem_dados("Efeito sobre o PIB nominal")
    else:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        ax.set_title("Efeitos sobre o PIB nominal")
        ax.plot(anos["year"], anos["gdp"], marker="o")
        ax.scatter(
                ponto_crise["year"], ponto_crise["gdp"], color="red", zorder=5, label="ano da crise"
            )
        ax.set_xlabel("Ano")
        ax.set_ylabel("PIB nominal")
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

# pib per capita
with col2:
    dados = anos.loc[anos["rgdpbarro"].notna(), ["year", "rgdpbarro"]]
    if len(dados) < 2:
        grafico_sem_dados("Efeito sobre o PIB per Capita")
    else:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        ax.set_title("Efeitos sobre o PIB per capita")
        ax.plot(anos["year"], anos["rgdpbarro"], marker="o")
        ax.scatter(
                ponto_crise["year"], ponto_crise["rgdpbarro"], color="red", zorder=5, label="ano da crise"
            )
        ax.set_xlabel("Ano")
        ax.set_ylabel("PIB per capita")
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)


if crise==1890:
    st.write("Na análise conjunta, o episódio de 1890 no Reino Unido assemelha-se mais a uma desaceleração cíclica com subida gradual do desemprego e ajuste moderado do produto (1892–1893) após um choque financeiro contido (a crise de Baring, célebre também pela contenção do pânico sem colapso sistémico total) do que a crises como a de 1893 ou 1930 nos EUA.")
elif crise==1974:
    st.write("Na análise conjunta, o episódio de 1974 retrata uma dinâmica típica de estagflação / abrandamento com inflação: o PIB nominal não cai (ao contrário de 1929–1933 ou 1873–1875), mas o investimento contrai por vários anos (1974–1977), o desemprego sobe progressivamente até 1977, o consumo e o PIB per capita perdem ritmo na metade da década e a exportação líquida sofre um forte défice em 1974 antes de melhorar gradualmente até 1978")
elif crise==1991:
    st.write("Na análise conjunta, 1991 apresenta um padrão de recuperação em dois tempos: consumo, PIB nominal e PIB per capita retomam a partir de 1992–1993, mas o desemprego só atinge o pico em 1993 e o investimento continua a recuar até 1995, evidenciando um ajustamento lento do crédito e do capital após o choque financeiro.")
elif crise==2007:
    st.write("Na análise conjunta, o choque de 2007 no Reino Unido destaca-se por uma recuperação pós-crise mais anémica e arrastada do que a dos EUA no mesmo período: enquanto os EUA já exibem recuperação visível no consumo, no PIB nominal e no início da queda do desemprego até 2011, o Reino Unido termina a janela (2011) com o consumo no ponto mais baixo, o investimento estagnado no fundo do poço, o desemprego ainda em trajetória ascendente e o PIB nominal bem abaixo do nível de 2007.")
