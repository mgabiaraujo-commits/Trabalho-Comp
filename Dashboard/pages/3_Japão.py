import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from Análise_Macroeconômica import moddata

st.title("Japão")
st.write("Seguem os dados da tabela referentes exclusivamente aos Estados Unidos.")
jap = moddata.loc[(moddata["country"] == "Japan")]
pais = jap
st.write(jap)

st.write("Abaixo podemos ver o crescimento do PIB com relação ao tempo sobreposto aos períodos de crise.")

#Começa gráfico
crises = jap.loc[jap["crisisJST"] > 0]

fig, ax = plt.subplots(figsize=(10, 5))
ax.set_title("PIB Japão")
ax.plot(jap["year"], jap["gdp"])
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

if crise==1871:
    st.write("O PIB per capita é o único indicador com série anual ininterrupta de 1870 a 1875, com o ponto vermelho assinalado em 1871 (~3,28). Ao contrário das crises industriais e financeiras maduras (como EUA 1893, 1907, 1930 ou 2007), o indicador não mostra uma queda brusca no ano da crise nem nos anos imediatamente seguintes: cresce de forma lenta e linear entre 1870 (~3,26) e 1874 (~3,35) e dá um salto acentuado em 1875 (~3,59)")
elif crise==1890:
    st.write("Na análise conjunta, este episódio de 1890 distingue-se por um recalibramento rápido do setor externo e do investimento no início da década de 1890 (com a exportação líquida a virar para positivo já em 1891–1892 e o investimento a atingir o fundo em 1892 antes de subir até 1894), ao mesmo tempo que o PIB nominal apresenta uma correção mais prolongada entre 1890 e 1893 antes de recuperar em 1894")
elif crise==1901:
    st.write("Este episódio de 1901 combina um PIB nominal em trajetória ascendente com fragilidades reais e externas após o choque: o investimento leva vários anos para tocar o fundo (1904) antes de disparar em 1905, enquanto o PIB per capita sofre um tombo imediato em 1902 e o consumo e a exportação líquida fecham a janela em 1905 em patamares inferiores aos do início do período")
elif crise==1907:
    st.write("Comparando os dois painéis de 1907, enquanto nos EUA o choque financeiro provocou uma contração imediata e concentrada em 1908 (no PIB, no consumo, no investimento e no emprego), nesta economia o impacto real foi mais suave e desfasado: o consumo não caiu, o produto apenas perdeu tração entre 1908 e 1910, e a contração do investimento e o ajuste positivo da exportação líquida ocorreram um ano mais tarde, em 1909.")
elif crise==1920:
    st.write("O episódio de 1920 evidencia uma dissociação marcante entre consumo e investimento/setor externo: enquanto o PIB per capita sofre um choque curto em 1920 e o consumo retoma imediatamente uma trajetória ascendente, o investimento entra numa contração plurianual até 1923, o PIB nominal enfrenta pressões deflacionárias e a exportação líquida aprofunda o défice ao longo do início da década de 1920.")
elif crise==1927:
    st.write("O episódio de 1927 no Japão ilustra um duplo choque encadeado: o pânico bancário de 1927 foi inicialmente amortecido em 1928–1929 (mantendo o produto, o consumo e o investimento em níveis relativamente firmes), mas a fragilidade financeira remanescente combinada com a deflação e a crise internacional de 1930–1931 provocou um colapso severo no investimento e uma contração pronunciada do PIB nominal, do PIB per capita e do consumo no final da janela.")
elif crise==1997:
    st.write("""O episódio de 1997 no Japão destaca-se pelo padrão de recessão de balanços com ajustamento lento e deflacionário: ao contrário de crises agudas em "V" (como EUA 1907), não há um colapso único e rápido, mas sim uma erosão contínua do investimento e subida persistente do desemprego até 2001, enquanto o superavit comercial em 1998–1999 funciona como principal válvula de escape externa.""")