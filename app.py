""" Dashboard com informacoes sobre vulcoes """
import streamlit as st
import dados

# Opções do selectbox de ordenação: texto exibido -> campo do registro
CAMPOS_ORDENACAO = {
    "Padrão (ordem do arquivo)": None,
    "Nome": "nome",
    "Altitude": "altitude_m",
    "Última erupção": "ultima_erupcao",
}

def montar_tabela(vulcoes):
    """Monta a tabela com as colunas tituladas de forma mais legível, usando objetos Vulcao."""
    tabela = []
    for registro in vulcoes:
        vulcao = dados.Vulcao.de_dicionario(registro)
        linha = {
            "Nome": vulcao.nome,
            "Tipo": vulcao.tipo,
            "Última Erupção": vulcao.erupcao_formatada(),
            "País": vulcao.pais,
            "Região": vulcao.regiao,
            "Altitude (m)": vulcao.altitude_m,
            "Faixa de Altitude": vulcao.faixa_altitude,
            "Latitude": vulcao.latitude,
            "Longitude": vulcao.longitude,
        }
        tabela.append(linha)
    return tabela

def listar_tipos(vulcoes):
    """Junta todos os tipos de vulcoes em um conjunto"""
    tipos = set()
    for vulcao in vulcoes:
        tipos.add(vulcao["tipo"])

    return tipos

def listar_regioes(vulcoes):
    """Junta todos as regioes de vulcoes em um conjunto"""
    regioes = set()
    for vulcao in vulcoes:
        regioes.add(vulcao["regiao"])

    return regioes

def busca_por_nome(vulcoes, busca):
    """Retorna vulcões que tem a busca no nome."""
    vulcoes_encontrados = []
    for vulcao in vulcoes:
        if busca.lower() in vulcao["nome"].lower():
            vulcoes_encontrados.append(vulcao)

    return vulcoes_encontrados

def filtrar_por_tipo(vulcoes, tipo):
    """Filtra os vulcoes e seleciona os vulcoes de acordo com o tipo pedido."""
    if tipo == "Todos":
        return vulcoes

    vulcoes_encontrados = []

    for vulcao in vulcoes:
        if tipo == vulcao["tipo"]:
            vulcoes_encontrados.append(vulcao)
    return vulcoes_encontrados

def filtrar_por_regiao(vulcoes, regiao):
    """Filtra os vulcoes e seleciona os vulcoes de acordo com a regiao pedida."""
    if regiao == "Todas":
        return vulcoes

    vulcoes_encontrados = []

    for vulcao in vulcoes:
        if regiao == vulcao["regiao"]:
            vulcoes_encontrados.append(vulcao)
    return vulcoes_encontrados

def encontrar_vulcao(vulcoes, titulo):
    """Devolve uma cópia do primeiro vulcão com esse nome (assim o catálogo original não é alterado)."""
    for vulcao in vulcoes:
        if vulcao["nome"] == titulo:
            return vulcao.copy()

def tipos_favoritos(favoritos, vulcoes):
    """Retorna o conjunto de tipos do catálogo que ainda não aparecem nos favoritos."""
    tipos_catalogo = listar_tipos(vulcoes)

    tipos_dos_favoritos = set()

    for favorito in favoritos.values():
        tipos_dos_favoritos.add(favorito["tipo"])

    tipos_disponiveis = tipos_catalogo - tipos_dos_favoritos
    return tipos_disponiveis

def listar_vulcoes(vulcoes):
    """Retorna uma lista com os nomes dos vulcoes."""
    nomes = []
    for vulcao in vulcoes:
        nomes.append(vulcao["nome"])
    return nomes

def montar_tabela_favoritos(favoritos):
    """Converte o dicionário de favoritos em lista para exibir na tabela."""
    tabela = []
    for nome, info in favoritos.items():
        linha = {
            "Nome": nome,
            "Tipo": info["tipo"],
            "País": info["pais"],
            "Região": info["regiao"],
            "Altitude (m)": info["altitude_m"],
            "Comentário": info["comentario"]
        }
        tabela.append(linha)
    return tabela

def main():
    st.set_page_config(page_title="Dashboard de Vulcões", page_icon="🌋", layout="wide")

    aba_catalogo, aba_favoritos, aba_tipos_de_vulcoes = st.tabs(["📖 Catálogo", "⭐ Favoritos", "🌋 Tipos de Vulcões"])

    #ABA CATALOGO
    with aba_catalogo:
        st.title("🌋 Dashboard de Vulcões")

        vulcoes = dados.ler_arquivo()

        col1, col2, col3, col4 = st.columns(4)

        pais_vulcoes, qtd_vulcoes_pais = dados.pais_com_mais_vulcoes(vulcoes)
        qtd_vulcoes = len(vulcoes)
        vulcao_recente = dados.vulcao_erupcao_mais_recente(vulcoes)

        col1.metric("Total de Vulcões", qtd_vulcoes)
        col2.metric("Países", len(dados.quantidade_vulcoes_por_pais(vulcoes)))
        col3.metric(label="País com mais vulcões", value=pais_vulcoes, delta=f"{qtd_vulcoes_pais} vulcões", delta_arrow="off")
        col4.metric(label="Vulcão com erupção mais recente", value=vulcao_recente["nome"], delta=f"País: {vulcao_recente['pais']} | Ano: {vulcao_recente['ultima_erupcao']}", delta_arrow="off")

        col_busca, col_filtro_tipo, col_filtro_regiao = st.columns(3)

        busca_nome = col_busca.text_input(label="🔎 Buscar pelo nome", type="search")
        opcao_tipo = col_filtro_tipo.selectbox("🏷️ Filtrar por tipo", ["Todos"] + sorted(listar_tipos(vulcoes)))
        opcao_regiao = col_filtro_regiao.selectbox("🌍 Filtrar por região", ["Todas"] + sorted(listar_regioes(vulcoes)))

        vulcoes_regiao = filtrar_por_regiao(vulcoes, opcao_regiao)
        vulcoes_tipo = filtrar_por_tipo(vulcoes_regiao, opcao_tipo)
        vulcoes_busca = busca_por_nome(vulcoes_tipo, busca_nome)

        if len(vulcoes_busca) == 0:
            st.warning("Nenhum vulcão encontrado!")
        else:
            col_ordem, col_sentido = st.columns(2)
            escolha_ordem = col_ordem.selectbox("↕️ Ordenar por", list(CAMPOS_ORDENACAO.keys()))
            decrescente = col_sentido.checkbox("Ordem decrescente")

            campo_ordem = CAMPOS_ORDENACAO[escolha_ordem]
            if campo_ordem is not None:
                vulcoes_busca = dados.ordenar_vulcoes(vulcoes_busca, campo_ordem, decrescente)

            st.caption(f"{len(vulcoes_busca)} vulcões encontrados")
            st.dataframe(montar_tabela(vulcoes_busca))

            nome_vulcao = st.selectbox("Escolha um vulcão", listar_vulcoes(vulcoes_busca))
            vulcao_escolhido = encontrar_vulcao(vulcoes_busca, nome_vulcao)
            st.caption(str(dados.Vulcao.de_dicionario(vulcao_escolhido)))

            if st.button(" Adicionar aos favoritos"):
                favoritos = dados.carregar_favoritos()
                if nome_vulcao in favoritos:
                    st.warning("Esse vulcão já está nos favoritos.")
                else:
                    dados.salvar_favorito(vulcao_escolhido)
                    st.success("Vulcão adicionado!")

    #ABA FAVORITOS
    with aba_favoritos:
        st.title("⭐ Vulcões Favoritos")

        favoritos = dados.carregar_favoritos()

        if len(favoritos) == 0:
            st.info("Nenhum favorito ainda. Adicione vulcões na aba Catálogo!")
        else:
            col1, col2, col3 = st.columns(3)
            col1.metric("Total de Favoritos", len(favoritos))
            col2.metric("Tipos não favoritados", len(tipos_favoritos(favoritos, vulcoes)))

            altitudes = [float(v["altitude_m"]) for v in favoritos.values() if v["altitude_m"] not in ("", "None")]
            maior_alt = max(altitudes) if altitudes else 0
            col3.metric("Maior Altitude", f"{maior_alt:.0f} m")

            st.dataframe(montar_tabela_favoritos(favoritos), hide_index=True, use_container_width=True)

            nome = st.selectbox("Escolha um favorito", list(favoritos.keys()))
            favorito = favoritos[nome]

            novo_comentario = st.text_input(label="Digite um comentario")

            if st.button("Remover favorito"):
                del favoritos[nome]
                dados.gravar_favoritos(favoritos)
                st.warning(f"O vulcao {nome} foi removido dos favoritos")
                st.rerun()
            if st.button("Editar favorito"):
                favorito.update({"comentario": novo_comentario})
                dados.gravar_favoritos(favoritos)
                st.warning("Vulcao foi editado!")
                st.rerun()

    #ABA TIPOS DE VULCÕES
    with aba_tipos_de_vulcoes:
        st.title("🌋 Tipos de Vulcões Mais Comuns")
        st.divider()

        st.subheader("Top 10 tipos mais comuns nos dados")
        ranking = dados.top_tipos(dados.ler_arquivo())
        st.bar_chart(
            [{"Tipo": tipo, "Quantidade": qtd} for tipo, qtd in ranking],
            x="Tipo",
            y="Quantidade",
        )
        st.divider()

        tipos_vulcao = dados.ler_tipos_de_vulcao()

        for linha in tipos_vulcao:
            st.header(linha["Tipo de Vulcão"])
            st.image(
                linha["Link da Foto"],
                caption=linha["Exemplo Famoso"]
            )
            st.markdown(f"Formato: {linha['Formato']}")
            st.markdown(f"Tipo de Erupção: {linha['Tipo de Erupção']}")
            st.divider()



if __name__ == "__main__":
    main()