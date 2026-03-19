# LangGraph: Orquestrando Agentes e Multiagentes

Aula prática introdutória (1 hora) sobre **LangGraph**, partindo de um agente simples com RAG até um sistema multiagente com papéis distintos.

**Domínio**: TechMart — Loja Online de Eletrônicos (central de atendimento)

---

## Estrutura do Projeto

```
Aula_Langgraph_Sprint_3/
├── README.md                        ← este arquivo
├── requirements.txt                 ← dependências Python
├── .env.example                     ← modelo de variáveis de ambiente
├── shared/
│   ├── __init__.py
│   └── llm.py                       ← inicialização do LLM (compartilhado)
├── data/
│   ├── kb/
│   │   ├── politicas_loja.md        ← base de conhecimento: políticas
│   │   └── faq_produtos.md          ← base de conhecimento: FAQ de produtos
│   ├── csv/
│   │   └── chamados.csv             ← base operacional de chamados
│   └── outputs/                     ← relatórios gerados pelo cenário 3
├── cenario_1_faq_rag.ipynb          ← Cenário 1: FAQ com RAG simples
├── cenario_2_multistep.ipynb        ← Cenário 2: Agente multi-step
└── cenario_3_multiagente.ipynb      ← Cenário 3: Sistema multiagente
```
Um outro notebook cenario_2_multistep_otimizado.ipynb contém o mesmo agente do cenário 2, porém com uma arquitetura hub/spoke otimizada (gabarito de um dos exercícios)

---

## Pré-requisitos

- **Python >=3.11+**
- **VS Code** com extensão Jupyter
- Chave de API da **OpenAI** (apesar de qualquer outro modelo suportado pelo Langchain também funcionar)

---

## Instalação

### 1. Crie um ambiente virtual

```bash
python3 -m venv .venv
source .venv/bin/activate   # macOS/Linux
# .venv\Scripts\activate    # Windows
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Configure as variáveis de ambiente

Edite o arquivo `.env` e insira sua chave da OpenAI (ou qualquer outro modelo/provedor de sua preferência):

```
OPENAI_API_KEY=sk-sua-chave-aqui
OPENAI_MODEL=gpt-5.2 
```

### 4. Selecione o kernel no VS Code

Ao abrir um notebook, selecione o kernel do ambiente virtual `.venv` criado acima.

---

## Roteiro da Aula
Atividade | Notebook |
Introdução: o que é LangGraph, por que orquestrar agentes | — |
**Cenário 1**: Agente FAQ com RAG e roteamento | `cenario_1_faq_rag.ipynb` |
**Cenário 2**: Agente multi-step com CSV + Web Search | `cenario_2_multistep.ipynb` |
**Cenário 3**: Sistema multiagente (Planner → Executor → Reviewer) | `cenario_3_multiagente.ipynb` |
Exercícios, discussão e próximos passos | — |

---

## Cenário 1 — FAQ com RAG Simples

### Objetivo
Apresentar os **conceitos fundamentais** do LangGraph: state, nodes, edges e conditional edges.

### O que o aluno aprende
- Definir um `StateGraph` com `TypedDict`
- Criar nós (funções Python)
- Conectar com edges fixas e condicionais
- Usar RAG com FAISS para retrieval de contexto

### Fluxo

```
[START] → [Classificar Pergunta] ─── "politicas" → [Buscar Políticas] ─┐
                                 └── "produtos"  → [Buscar Produtos]  ──┤
                                                                        └→ [Gerar Resposta] → [END]
```

### Dados utilizados
- `data/kb/politicas_loja.md` — políticas de troca, frete, pagamento, garantia, TechPoints
- `data/kb/faq_produtos.md` — notebooks, smartphones, periféricos, smart home, acessórios

### Perguntas de demonstração
1. "Qual o prazo para devolver um produto?"
2. "Qual notebook vocês recomendam para programação?"
3. "Vocês aceitam Pix? Tem desconto?"
4. "Quais monitores vocês vendem?"
5. "Como funciona o programa TechPoints?"

---

## Cenário 2 — Agente Multi-Step com Web Search + CSV

### Objetivo
Mostrar como um grafo pode ter **loops controlados** e compor **múltiplas ferramentas**.

### O que evolui em relação ao Cenário 1
- RAG + CSV + Web Search (4 ferramentas)
- Roteamento multi-step (loop)
- Múltiplas ações por consulta
- Escrita de dados (registrar chamados)
- `Annotated[list, add]` para acumular estado

### Fluxo

```
[START] → [Analisar Intenção] → [Roteador] ─┬→ [Buscar FAQ]        → [Roteador]
                                             ├→ [Consultar CSV]     → [Roteador]
                                             ├→ [Buscar Web]        → [Roteador]
                                             ├→ [Registrar Chamado] → [Roteador]
                                             └→ [Gerar Resposta]    → [END]
```

### Dados utilizados
- Mesmas bases FAISS do Cenário 1
- `data/csv/chamados.csv` — chamados de suporte com 12 registros fictícios

### Perguntas de demonstração
1. "Qual o prazo para devolver um produto?" (apenas FAQ)
2. "Qual o status do chamado da Maria Silva?" (apenas CSV)
3. "Meu TechBook Essentials está com a tela piscando. Qual a política de garantia? Já existe algum chamado parecido?" (FAQ + CSV)
4. "Sou o Pedro Henrique (pedro.h@email.com). Meu monitor TechView 27 QHD chegou com um pixel morto. Quero abrir um chamado." (registro no CSV)

---

## Cenário 3 — Sistema Multiagente

### Objetivo
Demonstrar a separação de responsabilidades entre **agentes especializados**.

### Arquitetura

```
[START] → [PLANNER] → [EXECUTOR] → [REVIEWER] → [END]
```

| Agente | Responsabilidade |
|---|---|
| **Planner** | Decompõe a solicitação em subtarefas |
| **Executor** | Executa cada tarefa com a ferramenta adequada |
| **Reviewer** | Revisa, consolida e gera relatório Markdown |

### Por que multiagente faz sentido aqui?
Quando uma solicitação exige planejamento, execução de múltiplas ferramentas e revisão da completude, separar esses papéis permite:
- Maior clareza de responsabilidade
- Melhor qualidade das prompts (cada agente é especialista)
- Possibilidade de iterar/realimentar

### Pergunta complexa de demonstração
> "Sou a Maria Silva (maria.silva@email.com). Meu TechBook Essentials está com a tela piscando. Já abri um chamado antes mas o problema continua. Quero saber: (1) qual a política de troca para esse caso, (2) o status do meu chamado anterior, (3) se esse modelo tem algum recall do fabricante, e (4) quero abrir um novo chamado urgente."

Esta pergunta exige:
1. Consulta FAQ → política de troca/garantia
2. Consulta CSV → chamado anterior da Maria Silva
3. Busca web → recall do fabricante
4. Registro CSV → novo chamado urgente
---

## Exercícios sugeridos

### Após o Cenário 1
1. Adicione uma 3ª base de conhecimento e uma nova rota
2. Use embeddings para classificar em vez do LLM
3. Adicione um nó de validação da resposta

### Após o Cenário 2
1. Crie um nó de priorização automática
2. Consulte o histórico do cliente antes de responder
3. Adicione um limite de loop no state

### Após o Cenário 3
1. Crie um feedback loop: Reviewer → Executor se houver lacunas
2. Adicione um 4º agente de classificação de urgência/sentimento
3. Exporte o relatório como HTML em vez de Markdown

---

## Dados Fictícios

Todos os dados foram gerados para a demonstração e são coerentes entre si:

- **politicas_loja.md**: políticas de troca (7/30 dias), frete (grátis acima de R$ 299), pagamento (Pix 5% desconto, cartão 12x, boleto 3%), garantia (legal 90 dias + fabricante 12 meses + estendida), programa TechPoints
- **faq_produtos.md**: notebooks (Essentials, Dev Pro, Creator), smartphones (Samsung, iPhone, Motorola, Xiaomi), periféricos (teclados, mouses, monitores), smart home, acessórios
- **chamados.csv**: 12 chamados com clientes, categorias, status e resoluções variados

---
