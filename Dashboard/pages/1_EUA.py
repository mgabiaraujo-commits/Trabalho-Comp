import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from Análise_Macroeconômica import moddata

st.title("Estados Unidos")
st.write("Seguem os dados da tabela referentes exclusivamente aos Estados Unidos.")
usa = moddata.loc[(moddata["country"] == "USA")]
pais = usa
st.write(usa)

st.write("Abaixo podemos ver o crescimento do PIB com relação ao tempo sobreposto aos períodos de crise.")

#Começa gráfico
crises = usa.loc[usa["crisisJST"] > 0]

fig, ax = plt.subplots(figsize=(10, 5))
ax.set_title("PIB EUA")
ax.plot(usa["year"], usa["gdp"])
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

if crise==1873:
    st.write("O painel mostra um padrão clássico de choque financeiro seguido de ajuste real: 1873 marca o ponto de virada (com pico no PIB nominal e no PIB per capita e início de enfraquecimento do investimento), 1874–1875 concentram o aperto/contração (queda do investimento, recuo do PIB nominal e estagnação do consumo, enquanto a exportação líquida melhora) e 1876–1877 sinalizam recuperação gradual na maioria das séries.")
elif crise==1893:
    st.write("No conjunto, o painel retrata uma crise muito mais severa na atividade real e no emprego do que a de 1873: o choque financeiro começa a derrubar o investimento, o produto e a disparar o desemprego já em 1893, mas o fundo da recessão concentra-se em 1894 (vale do consumo, do PIB nominal e do PIB per capita, e pico do desemprego), seguido por uma recuperação irregular marcada por uma nova desaceleração em 1896 antes da retomada mais firme em 1897.")
elif crise==1907:
    st.write('No conjunto, o Pânico de 1907 caracteriza-se como uma crise aguda, porém de curta duração (em formato de "V"): como o colapso financeiro ocorreu no outono de 1907, os piores efeitos reais concentram-se em 1908 (vale do investimento, consumo, PIB nominal e PIB per capita, e pico do desemprego), mas já em 1909 todos os indicadores mostram forte recuperação.')
elif crise==1930:
    st.write("O ponto central da análise conjunta é que 1930 se destaca pela sincronia negativa entre demanda interna e setor externo: sem o amortecedor das exportações líquidas e com o investimento próximo de zero, a contração de emprego, consumo e PIB torna-se muito mais profunda e duradoura do que nos pânicos financeiros anteriores.")
elif crise==1984:
    st.write("Na análise conjunta, 1984 contrasta fortemente com as crises financeiras sistémicas mais antigas da amostra: trata-se de um episódio financeiro contido no seio de uma fase de expansão real e queda do desemprego, onde o principal desequilíbrio visível nos gráficos está no aprofundamento do défice comercial (exportação líquida) e no arrefecimento tardio do investimento na segunda metade da década.")
elif crise==2007:
    st.write("Na análise conjunta de toda a série, a crise de 2007 situa-se num ponto intermédio severo entre os choques curtos de balanço (como 1907) e a catástrofe sistémica e deflacionária de 1930: há uma contração relevante do investimento, do consumo e do PIB per capita até 2009–2010 e um desemprego que demora a ceder, mas com recuperação mais rápida do PIB nominal e menor destruição do comércio global do que na Grande Depressão.")

