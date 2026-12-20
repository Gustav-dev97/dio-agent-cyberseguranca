# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa código ou configuração como um profissional de AppSec: contexto, impacto, probabilidade e severidade | "Esse login tem alguma falha de segurança?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🔐 Análise de vulnerabilidades**

```
Analisa este código/configuração como um especialista em AppSec:
[cole o código, a configuração, ou descreva o cenário de infraestrutura]
Me ajuda a entender a falha, o impacto dela e como corrigir.
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── app.py                   App de laboratório, vulnerável de propósito (teste da skill de segurança)
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md   Vulnerabilidade, ameaça, risco, tríade CID e boas práticas
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
│   └── vulnerability-analysis/  Skill de mentoria em AppSec
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🛡️ Especialização: mentor de segurança (AppSec)

Esta versão do DIO Agent foi evoluída para o desafio de código de Cyber Segurança do bootcamp Santander/DIO, ganhando uma especialização em **análise de vulnerabilidades**.

**Por quê essa especialização:** a maior parte do aprendizado de segurança falha em um de dois extremos — teoria solta demais, ou um "aqui está o exploit pronto" que ensina a copiar em vez de entender. A ideia aqui foi fazer o agente se comportar como um profissional de AppSec de verdade: ele **pergunta o contexto antes de sugerir qualquer comando**, nomeia a vulnerabilidade com precisão, explica a exploração em conceito (citando a técnica correspondente do [MITRE ATT&CK](https://attack.mitre.org/) quando possível), avalia **impacto, probabilidade e severidade** sempre no mesmo formato, e guia a correção sem entregá-la pronta.

**Arquivos criados ou alterados:**

| Arquivo | O que mudou |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Nova skill: o roteiro de análise de segurança que o agente segue |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas (o que ela faz e por quê) |
| `agent/knowledge/security-basics.md` | Novo arquivo de conhecimento: vulnerabilidade, ameaça, risco, tríade CID, falhas web comuns e boas práticas de defesa |
| `agent/persona.md` | Novo trecho descrevendo como o agente se comporta ao atuar como mentor de segurança |
| `AGENTS.md` | Nova linha na tabela de skills + referência ao novo arquivo de conhecimento |
| `README.md` (este arquivo) | Nova linha na tabela de skills, novo modelo de prompt, e esta seção |
| `app.py` | App de laboratório com uma falha de SQL Injection intencional, para testar a skill |

**Melhoria escolhida (das sugeridas no desafio):** *"Fazer a análise sair sempre no mesmo formato, com impacto, probabilidade e severidade, para comparar casos."* Em vez de criar uma skill separada só para isso, essa padronização foi embutida como etapa fixa dentro do próprio processo da skill `vulnerability-analysis` (veja o passo 4 do `SKILL.md`) — assim, toda vulnerabilidade analisada pelo agente, em qualquer conversa, sai no mesmo formato comparável.

**Como testar (reproduzindo o caminho da Expert):**

1. Com o harness aberto **na pasta deste projeto** (onde está o `AGENTS.md`), rode `python app.py` para ver a falha de SQL Injection em ação — experimente um login normal e depois `admin' --` como usuário, com qualquer senha.
2. Peça ao agente, como especialista em AppSec, para analisar o `app.py`. Ele deve perguntar o contexto antes de agir, encontrar a falha, explicar a exploração, citar a técnica do MITRE ATT&CK e te guiar na correção (consulta parametrizada).
3. Corrija o código com a ajuda do agente e peça uma nova varredura, para confirmar que a falha foi mitigada.

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
