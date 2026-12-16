import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from Análise_Macroeconômica import moddata

st.title("Portugal")
st.write("Seguem os dados da tabela referentes exclusivamente aos Estados Unidos.")
port = moddata.loc[(moddata["country"] == "Portugal")]
pais = port
st.write(port)

st.write("Abaixo podemos ver o crescimento do PIB com relação ao tempo sobreposto aos períodos de crise.")

#Começa gráfico
crises = port.loc[port["crisisJST"] > 0]

fig, ax = plt.subplots(figsize=(10, 5))
ax.set_title("PIB Portugal")
ax.plot(port["year"], port["gdp"])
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
    st.write("Assim como o caso do Japão em 1871, o episódio de Portugal em 1890 combina restrição de séries históricas (sem dados de investimento, desemprego ou consumo) com uma trajetória de contração/instabilidade do produto no início da década de 1890 — em particular a queda do PIB nominal até 1892 e a instabilidade do PIB per capita até 1894 —, enquanto o défice externo se reduz temporariamente entre 1890 e 1892 antes de voltar a oscilar.")
elif crise==1920:
    st.write("Este episódio de 1920 destaca-se pelo forte recuo do PIB nominal em 1920–1921 acompanhado de expansão do consumo e do PIB per capita até 1923 e défice externo contínuo, sem séries disponíveis de investimento ou desemprego para complementar a leitura interna")
elif crise==1923:
    st.write("Este episódio de 1923 mostra uma recuperação mais forte na segunda metade da janela (1925–1927) — com salto do PIB nominal a partir de 1925, crescimento do consumo e pico do PIB per capita em 1927 —, mas contrasta com o alargamento do défice na exportação líquida até 1927 e com a ausência de séries de investimento e desemprego.")
elif crise==1931:
    st.write("Este episódio de 1931 mostra um contraste claro em relação ao colapso prolongado de 1929–1933 nos EUA: o PIB nominal atinge o fundo em 1932 e recupera até 1934, o consumo e o PIB per capita avançam de forma marcante até 1934 (com recuo em 1935), e a exportação líquida alivia em 1931–1932 antes de voltar a deteriorar-se até 1935, embora sem dados de investimento e desemprego para avaliar o quadro completo.")
elif crise==2008:
    st.write("Este episódio de 2008 destaca-se por um agravamento tardio e cumulativo na segunda metade da janela (2010–2012): após uma oscilação inicial em 2008–2010, o investimento, o consumo, o PIB nominal e o PIB per capita deterioram-se de forma sincronizada até 2012, o desemprego escala além de 15% e a redução do défice externo reflete o aperto e a contração da atividade doméstica")

