# Raio-X do Mercado de Dados no Brasil (State of Data Brazil)

Análise exploratória de dados sobre o mercado de trabalho na área de dados e Inteligência Artificial no Brasil, construída em Python a partir dos dados oficiais da pesquisa **State of Data Brazil** (realizada pela comunidade **Data Hackers** em parceria com a **Bain & Company**, disponível em [`data-hackers-br/state-of-data-brazil`](https://github.com/data-hackers-br/state-of-data-brazil)).

O projeto analisa **22.686 respostas harmonizadas** ao longo de **6 edições** (`2019`, `2021`, `2022`, `2023`, `2024/25` e `2025/26`), com foco em **20.409 profissionais ativos no mercado com salário informado**, para responder a perguntas práticas de carreira e negócio.

---

## Resumo Executivo

- **Onde está o mercado:** **Analista de Dados** (27,4%), **Engenheiro(a) de Dados** (19,7%) e **Cientista de Dados** (19,4%) lideram em volume na edição `2025/26`. O **Sudeste** concentra **64,9%** dos profissionais ativos, e o nível **Júnior** representa **15,9%** da amostra.
- **Escada salarial clara:** a mediana salarial mensal praticamente **dobra** nos primeiros degraus de carreira em `2025/26` — **Júnior (R$ 3.500)** → **Pleno (R$ 7.000)** → **Sênior (R$ 14.000)** → **Especialista/Staff+ e Gestor (R$ 18.000)**.
- **Descompasso no modelo de trabalho:** o trabalho **100% remoto** caiu de **56,4%** (2021) para **39,7%** (2025/26), enquanto o **presencial** avançou de **13,9%** para **20,8%**. Porém, apenas **1,9%** dos profissionais consideram o presencial ideal — **85,1%** preferem **híbrido flexível (43,0%)** ou **remoto (42,1%)**.
- **IA Generativa virou padrão básico:** o uso geral saltou de **81,0%** (2023) para **98,1%** (2025/26), com ferramentas **pagas pela empresa** subindo de **6,4%** para **42,4%** e soluções de código (**Copilot / IA para código**) alcançando **29,8%**.

---

## Perguntas de Negócio

1. **Quem trabalha com dados no Brasil?** Distribuição por cargo, nível de senioridade e região.
2. **Quanto ganha um profissional de dados?** Mediana salarial por senioridade, grupo de cargo, região e evolução histórica (`2021`–`2025/26`).
3. **Remoto, híbrido ou presencial?** Evolução do modelo atual e comparação com a preferência ideal dos profissionais.
4. **O que esperar para iniciar e crescer na área?** Tempo de experiência, formação acadêmica e adoção de IA generativa por senioridade.

---

## Principais Achados e Visualizações

### 1. Perfil dos Profissionais: Cargos e Distribuição Regional

![Quem trabalha com dados no Brasil?](outputs/figures/01_perfil_cargos_regiao.png)

- **Três cargos dominam a área:** em `2025/26`, **Analista de Dados** (27,4%), **Engenheiro(a) de Dados** (19,7%) e **Cientista de Dados** (19,4%) somam **66,5%** dos profissionais que informaram cargo, seguidos por **Analista de BI** (9,8%).
- **Forte concentração no Sudeste:** **64,9%** dos profissionais ativos estão no Sudeste, seguidos por Sul (16,4%), Nordeste (10,5%), Centro-Oeste (7,1%) e Norte (1,2%).
- **Entrada mais competitiva:** **Sênior** (26,6%) e **Pleno** (24,1%) compõem metade da amostra, enquanto **Júnior** representa **15,9%** dos profissionais ativos.

---

### 2. Remuneração: Nível, Cargo e Evolução Histórica

![Quanto ganha um profissional de dados no Brasil?](outputs/figures/02_salario_por_nivel_e_cargo.png)

![Evolução salarial por senioridade](outputs/figures/03_evolucao_salarial_senioridade.png)

- **Progressão acelerada após a entrada:** a mediana em `2025/26` sai de **R$ 3.500** (Júnior) para **R$ 7.000** (Pleno), **R$ 14.000** (Sênior) e **R$ 18.000** (Especialista/Staff+ e Gestor).
- **Engenharia e ML/IA no topo:** **Eng. de ML / IA** apresenta mediana de **R$ 18.000**, seguido por **Engenheiro(a) de Dados**, **Analytics Engineer** e **Product Manager** (**R$ 14.000**). Carreiras de **Análise (Dados, BI e Negócios)** têm mediana de **R$ 7.000**, refletindo maior presença de profissionais juniores.
- **Estabilidade na base vs. avanço no topo (`2021`–`2025/26`):** as medianas de **Júnior (R$ 3.500)** e **Pleno (R$ 7.000)** permaneceram estáveis nas faixas salariais ao longo das 5 edições, enquanto **Gestor** avançou em `2023` (R$ 14.000 → R$ 18.000) e **Sênior** avançou em `2024/25` (R$ 10.000 → R$ 14.000).
- **Nivelamento regional:** todas as 5 regiões registram mediana geral de **R$ 10.000** em `2025/26`, reflexo da coleta em faixas discretas e da padronização salarial impulsionada pelo trabalho remoto.

---

### 3. Modelo de Trabalho: Realidade vs. Preferência

![Evolução do modelo de trabalho e comparação atual vs. ideal](outputs/figures/04_modelo_trabalho_evolucao_e_ideal.png)

- **Recuo do remoto e alta do presencial:** entre `2021` e `2025/26`, o formato **Remoto** caiu de **56,4%** para **39,7%**, enquanto **Híbrido fixo** dobrou de **10,2%** para **20,0%** e **Presencial** subiu de **13,9%** para **20,8%**.
- **Forte tensão entre oferta e desejo:** em `2025/26`, **20,8%** atuam presencialmente, mas só **1,9%** apontam esse formato como ideal. Em contrapartida, **43,0%** preferem **Híbrido flexível** e **42,1%** preferem **Remoto**.

---

### 4. Experiência, Formação e Adoção de IA Generativa

![Experiência e formação acadêmica por senioridade](outputs/figures/05_experiencia_e_formacao_por_nivel.png)

![Adoção de IA Generativa no mercado de dados](outputs/figures/06_adocao_ia_generativa.png)

- **Experiência na porta de entrada:** **81,9%** dos profissionais **Júnior** têm até 2 anos de experiência em dados (**32,6%** com menos de 1 ano e **49,3%** de 1 a 2 anos).
- **Formação acadêmica cresce com a senioridade:** **80,3%** dos profissionais **Júnior** são graduados (38,9%) ou estudantes/sem graduação formal (41,4%). Já em **Especialista/Staff+** e **Gestor**, mais de **74%** possuem pós-graduação, mestrado ou doutorado.
- **IA Generativa consolidada no dia a dia:** entre respondentes do bloco técnico de IA (cargos de gestão não respondem a esse bloco), o uso geral foi de **81,0%** (`2023`) para **98,1%** (`2025/26`), incluindo **97,4%** no nível Júnior.
- **Migração para ferramentas pagas e copilots:** o uso de soluções *apenas gratuitas* caiu de **59,4%** (`2023`) para **22,0%** (`2025/26`), enquanto ferramentas **pagas pela empresa** saltaram de **6,4%** para **42,4%** — sendo **30,5%** entre juniores e **53,3%** entre Especialista/Staff+.

---

## Metodologia e Decisões de Limpeza de Dados

Toda a auditoria e preparação dos dados está documentada no notebook [`01_exploracao_e_limpeza.ipynb`](notebooks/01_exploracao_e_limpeza.ipynb), aplicando práticas reais de mercado:

1. **Separação `raw` vs. `processed`:** os dados brutos em `data/raw/` permanecem intactos; toda a análise parte da base tratada em `data/processed/state_of_data_limpo.csv` (`22.686` linhas × `35` colunas).
2. **Preservação de linhas idênticas sem ID:** a pesquisa é anônima e não possui identificador único por pessoa. As **862 linhas** exatamente iguais foram mantidas para não distorcer a amostra real.
3. **Tratamento de faixas salariais abertas (`inf`):** **383 respostas** das faixas superiores (*"Acima de R$ 25.001/mês"* e *"Acima de R$ 40.001/mês"*) possuíam `sal_max = inf`. Foi criada a coluna `salario_estimado` (ponto médio nas faixas fechadas e piso `sal_min` nas abertas) combinada ao uso da **mediana** para evitar distorções.
4. **Respeito ao histórico de entrada de perguntas:** `modelo_atual` passou a existir em `2021` e `uso_ia_generativa` em `2023`; cada análise temporal respeita o período em que a pergunta foi aplicada.
5. **Engenharia de variáveis para IA Generativa:** as **40 combinações de texto longo** da pergunta de múltipla escolha `uso_ia_generativa` foram convertidas em indicadores objetivos (`usa_ia_generativa`, `ia_apenas_gratuita`, `ia_paga_empresa`, `ia_paga_proprio_bolso` e `ia_codigo_copilot`).

---

## Recomendações Práticas para Iniciantes

1. **Mire nas portas de entrada com maior volume:** vagas de **Analista de Dados** e **Analista de BI** concentram grande parte das oportunidades iniciais antes de uma especialização para Engenharia de Dados ou ML/IA.
2. **Construa base técnica antes de buscar pós-graduação:** a maioria dos profissionais juniores ainda está na graduação ou recém-formada — portfólio prático com projetos reais pesa mais na primeira vaga.
3. **Adote IA Generativa com senso crítico:** quase 100% do mercado já utiliza IA no fluxo diário; saber usar assistentes para acelerar SQL, Python e documentação (validando sempre os resultados) já é requisito básico.
4. **Prepare-se para colaboração assíncrona:** mesmo com o avanço do presencial/híbrido, cerca de **60%** dos profissionais seguem em modelos remotos ou híbridos flexíveis, onde comunicação escrita e código bem documentado fazem diferença.

---

## Stack e Estrutura do Projeto

- **Linguagem e Bibliotecas:** Python, `pandas`, `matplotlib`, `seaborn`, `jupyter`, `ipykernel`

```text
projeto_dados/
├── data/
│   ├── raw/
│   │   └── state_of_data_harmonized.csv      # Base oficial sem alterações
│   └── processed/
│       └── state_of_data_limpo.csv           # Base limpa e enriquecida
├── notebooks/
│   ├── 01_exploracao_e_limpeza.ipynb         # Auditoria, limpeza e feature engineering
│   └── 02_analise_e_visualizacoes.ipynb      # Análises das 4 perguntas e gráficos
├── outputs/
│   └── figures/                              # 6 gráficos em alta resolução (300 dpi)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Como Reproduzir Localmente

```powershell
# 1. Clonar o repositório e acessar a pasta
git clone https://github.com/jomosine/raio-x-mercado-dados-brasil.git
cd raio-x-mercado-dados-brasil

# 2. Criar e ativar o ambiente virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Executar os notebooks na ordem
jupyter nbconvert --to notebook --execute --inplace notebooks/01_exploracao_e_limpeza.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/02_analise_e_visualizacoes.ipynb

# 5. Iniciar o dashboard interativo (Streamlit)
streamlit run app.py
```

---

## Fonte e Licença dos Dados

- **Fonte:** Pesquisa **State of Data Brazil** — [Data Hackers](https://www.datahackers.com.br/) e Bain & Company ([repositório oficial](https://github.com/data-hackers-br/state-of-data-brazil)).
- **Licença dos dados originais:** `CC BY-NC-SA 4.0`.
