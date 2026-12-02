# dashboard-vulcoes

# 🌋 Dashboard de Vulcões

**Membros:** Bruna Steffens, Leticia Galego, Nathany Ferreira

**Dataset:** vulcoes.csv + volcano.si.edu

**App publicado:** [Dashboard de Vulcões](https://dashboard-vulcoes-python.streamlit.app/)

## Funcionalidades
- [x] Leitura do CSV
- [x] Conversão das colunas
- [x] Mostrar no mínimo 3 métricas sobre o dataset
- [x] Classificar os registros em faixas a partir de uma coluna numérica e mostrar a faixa na tabela
- [x] Uma tabela com os dados e nomes de coluna legíveis
- [x] Uma busca por texto que não diferencie maiúsculas de minúsculas
- [x] Um filtro por categoria, com as opções dos próprios dados (sem escrever à mão) e uma opção para
mostrar todos
- [x] Busca e filtro funcionando juntos
- [x] Uma mensagem quando nenhum resultado for encontrado
- [x] Código organizado em funções e módulos, com nomes que façam sentido no tema do grupo
- [x] App publicado no Streamlit Community Cloud

### Novas funcionalidades

- Sistema de favoritos, permitindo adicionar e remover vulcões do catálogo.
- Possibilidade de adicionar e editar comentários nos vulcões favoritos.
- Armazenamento dos favoritos em arquivo CSV.
- Exibição de informações dos favoritos, incluindo quantidade, tipos ainda não favoritados e maior altitude.
- Nova aba com informações sobre os tipos de vulcões mais comuns, incluindo ranking e imagens.
- Ordenação dos vulcões por nome, altitude e última erupção, em ordem crescente ou decrescente.
- Filtro por região, funcionando em conjunto com os demais filtros.

### Conceitos de programação utilizados

- **Dicionários:** utilização de métodos como `.items()`, `.keys()`, `.values()`, `.copy()` e `.update()`, além de inserção, alteração e remoção de elementos.
- **Arquivos:** leitura, gravação, atualização e remoção de favoritos utilizando arquivos CSV.
- **List comprehension:** utilização para filtrar e organizar dados do catálogo.
- **Tuplas:** retorno de dois valores pela função `pais_com_mais_vulcoes()`, utilizando desempacotamento.
- **Sets:** identificação dos tipos e regiões existentes no catálogo, além de operações de diferença entre conjuntos.
- **Ordenação:** utilização de `sorted()` com `lambda` para ordenar os vulcões por diferentes atributos.

### Bônus: Programação Orientada a Objetos (POO)

Foi criada a classe `Vulcao`, no módulo `dados.py`, para representar os vulcões do catálogo.

A classe possui:
- Construtor `__init__`, responsável por inicializar os atributos.
- Método `de_dicionario()`, para criar objetos a partir dos registros do catálogo.
- Método `erupcao_formatada()`, para formatar o ano da última erupção.
- Método `altitude_formatada()`, para formatar a altitude.
- Método especial `__str__()`, para apresentar as informações do vulcão em formato textual.

A classe é utilizada no aplicativo para organizar e apresentar os dados dos vulcões.

## Funcionalidade extra
Menu lateral com uma nova página com os tipos de vulcões mais comuns (top 10)

## Como rodar
Clique em Fork (canto superior direito) para criar a sua cópia deste repositório.

No VS Code: Ctrl+Shift+P → Git: Clone → cole o link do repositório.

No terminal do VS Code (PowerShell), dentro da pasta do repositório:

```bash
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass   # libera o script de ativação só nesta janela
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py