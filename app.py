import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title= "FinAI",
    page_icon="💚",
    layout= "wide"
)

st.title("💚 FinAI")
st.subheader("Seu copiloto financeiro inteligente")

st.write(
    "Um MVP criado com Python para organizar receitas, despesas, metas financeiras"
    "e responder perguntas simples sobre finanças pessoais."
)

# ===========================
# Leitura dos dados
# ===========================

df = pd.read_csv("dados.csv")
df.reset_index(inplace=True)
df.rename(
    columns={"index": "id"},
    inplace=True
)

# ===========================
# Cáculos Financeiros 
# ===========================

receitas = df[df["tipo"] == "Receita"]["valor"].sum()
despesas = df[df["tipo"] == "Despesa"]["valor"].sum()
saldo = receitas - despesas

# ===========================
# Indicadores 
# ===========================

col1, col2, col3 = st.columns(3)

col1.metric("💰 Receitas", f"R$ {receitas:.2f}")
col2.metric("💸 Despesas", f"R$ {despesas:.2f}")
col3.metric("💚 Saldo", f"R$ {saldo:.2f}")

# ===========================
# Gráfico de despesas
# ===========================

st.divider()
st.subheader("📊 Gastos por Categoria")
despesas_df = df[df["tipo"] == "Despesa"]
fig = px.pie(
    despesas_df,
    values="valor",
    names="categoria",
    title="Distribuição das despesas"
)
st.plotly_chart(fig, use_container_width=True)
 # ============================
 # Todas as movimentações
 # ============================

st.divider()
st.subheader("  Todas as movimentações")

st.dataframe(
    df,
use_container_width=True
    )

# ==========================
# Editar Movimentação
# ==========================

st.divider()
st.subheader(" Editar Movimentação")
id_editar = st.selectbox(
    "Selecione o ID para editar",
    df["id"],
    key="editar"
)
linha = df[df["id"] == id_editar].iloc[0]
nova_categoria = st.text_input(
    "Categoria",
    value=linha["categoria"],
    key="categoria_editar"
)
novo_tipo = st.selectbox(
    "Tipo",
    ["Receita", "Despesa"],
    index=0 if linha["tipo"] == "Receita" else 1,
    key="tipo_editar"
)
novo_valor = st.number_input(
    "Valor",
    value=float(linha["valor"]),
    min_value=0.0,
    step=10.0,
    key="valor_editar"
)
if st.button("Salvar Alterações"):
    df.loc[df["id"] == id_editar, "categoria"] = nova_categoria
    df.loc[df["id"] == id_editar, "tipo"] = novo_tipo
    df.loc[df["id"] == id_editar, "valor"] = novo_valor

    df = df.drop(columns=["id"])
    df.to_csv(
        "dados.csv",
        index=False
    )
    st.success("Movimentação atualizada com sucesso!")
    st.rerun()



# ===========================
# Excluir Lançamento
# ===========================


id_excluir = st.selectbox(
    "Selecione o ID",
    df["id"]
)
if st.button("Excluir"):
    df = df[df["id"] != id_excluir]
    df = df.drop(columns=["id"])
    df.to_csv(
        "dados.csv",
        index=False
    )
    st.success("Movimentação excluída com sucesso!")
    st.rerun()


# ===========================
# Assistente Financeiro
# ===========================

st.divider()
st.subheader(" 🤖 Assistente Financeiro")
pergunta = st.text_input(
    "Faça uma pergunta:",
    placeholder="Ex.: Como posso economizar dinheiro?"

)
if pergunta:
    pergunta = pergunta.lower()
    if"economizar" in pergunta:
        st.success(
            """ Algumas dicas para economizar:
            - Defina um orçamento mensal.
            - Evite compras por impulso.
            - Monte uma reserva de emergência.
            - Analise seus maiores gastos antes de cortar despesas menores.
            """
        )
    elif "saldo" in pergunta:
        st.success(
            f"Seu saldo atual é de R$ {saldo:.2f}."
        )
    elif "maior gasto" in pergunta:
        maior = despesas_df.sort_values(
            by="valor",
            ascending=False
        ).iloc[0]
        st.success(
            f"Seu maior gasto é com {maior['categoria']}, no valor de R$ {maior['valor']:.2f}"
        )
    elif "receita" in pergunta:
        st.success(
            f"Suas receitas somam R$ {receitas:.2f}."
        )
    elif "despesa" in pergunta:
        st.success(
            f"Você possui R$ {despesas:.2f} em despesas cadastradas."
        )
    elif "categoria" in pergunta:
        categorias = ", ".join(df["categoria"])

        st.success(
            f"As categorias cadastradas são: {categorias}."
        )
    elif "gastei mais" in pergunta:
        maior = despesas_df.loc[
            despesas_df["valor"].idxmax()
        ]
        st.success(
            f"Você gastou mais com {maior['categoria']} (R$ {maior['valor']:.2f})."
        )
    elif "economia" in pergunta:
        porcentagem = (saldo / receitas) * 100
        st.success(
            f"Você conseguiu guardar aproximadamente {porcentagem:.1f}% da sua receita."
        )
    else:
        st.info(
            "Ainda estou aprendendo. Tente perguntar sobre saldo, receitas, maior gasto ou como economizar."
        )


# =========================
# Nova movimentação
# =========================

st.divider()
st.subheader("➕ Nova Movimentação")
categoria = st.text_input("Categoria")
tipo = st.selectbox(
    "Tipo",
    ["Receita", "Despesa"]
)
valor = st.number_input(
    "Valor (R$)",
    min_value=0.0,
    step=10.0
)
if st.button("Adicionar"):
    if categoria == ""or valor <= 0:
        st.warning("Preencha a categoria e informe um valor maior que zero.")
    else:
        nova_linha = pd.DataFrame({
            "categoria": [categoria],
            "tipo": [tipo],
            "valor": [valor]
        })
        nova_linha.to_csv(
            "dados.csv",
            mode= "a",
            header=False,
            index=False
        )
        st.success("Movimentação adicionada com sucesso!")
        st.rerun()

       



































































