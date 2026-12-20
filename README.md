# 🛡️ DIO Agent Cyber

> O [DIO Agent](https://github.com/digitalinnovationone/dio-agent) especializado como **mentor de cibersegurança**: ele analisa uma vulnerabilidade com você do jeito que um profissional de segurança faria.

Projeto do Desafio de Projeto da [DIO](https://dio.me). Nenhum modelo foi treinado: o agente aprende só pelo que está escrito nos arquivos Markdown deste repositório (skill, conhecimento e persona).

---

## 🎯 A especialização, e por quê

Um chat genérico, quando recebe um código vulnerável, costuma responder direto: "isso é SQL Injection, troque por isso". Funciona, mas não ensina a pensar como alguém de segurança, e, num cenário de infraestrutura, pode sugerir comandos sem saber nada do ambiente.

Aqui o DIO Agent passou a:

1. **Perguntar o contexto antes de agir**: o que é o alvo, se é laboratório ou produção, se é seu, onde está exposto, que dados protege.
2. **Identificar e explicar** a falha, citando CWE e a técnica do MITRE ATT&CK quando houver.
3. **Avaliar o risco** com impacto (tríade CIA), probabilidade e severidade, sempre justificando.
4. **Orientar a correção e validá-la** com uma nova análise.
5. **Seguir regras defensivas**: só ambiente próprio ou autorizado, prova de conceito mínima, nada de inventar identificadores.

Escolhi essa especialização porque segurança é uma área em que a resposta certa depende do contexto, e o hábito de perguntar antes de agir é justamente o que separa um profissional de um copia-e-cola.

---

## ⭐ Melhoria escolhida: relatório sempre no mesmo formato

Das ideias para evoluir, escolhi **fazer a análise sair sempre no mesmo formato**, com impacto, probabilidade e severidade, para comparar casos. Para isso:

- A skill termina toda análise com o bloco **Relatório de análise** (etapa 7 do [`SKILL.md`](skills/vulnerability-analysis/SKILL.md)).
- O [`security-basics.md`](agent/knowledge/security-basics.md) define critérios para cada nível de impacto e probabilidade e uma **matriz de severidade 3×3**, para que a classificação seja consistente e não "no chute".

Como complemento, também testei a skill com outros cenários (configuração insegura, infraestrutura e limite ético), descritos em [`docs/cenarios-de-teste.md`](docs/cenarios-de-teste.md).

Exemplo do formato:

```
## Relatório de análise
- Alvo: lab/vulneravel/app.py — login local, laboratório
- Falha: SQL Injection (CWE-89)
- Onde: função login(), montagem da variável `consulta`
- Técnica MITRE ATT&CK: T1190 Exploit Public-Facing Application (se exposto)
- Impacto: Alto — confidencialidade e integridade (acesso a qualquer conta)
- Probabilidade: Alta — técnica conhecida, sem autenticação prévia
- Severidade: Crítica
- Correção: consulta parametrizada com placeholders `?`
- Defesas extras: hash de senha com sal; usuário do banco com menor privilégio; não logar SQL
- Status: Aberta
```

---

## 🗂️ Arquivos criados ou alterados

| Arquivo | Tipo | O que mudou |
|---------|------|-------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Skill (novo)** | Roteiro de 8 etapas que o agente segue, com regras defensivas e o formato padrão do relatório |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Skill (novo)** | Explicação da skill para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Conhecimento (novo)** | Vulnerabilidade, ameaça e risco; tríade CIA; matriz de severidade; OWASP, CWE, MITRE ATT&CK; boas práticas; ética |
| [`agent/persona.md`](agent/persona.md) | **Persona (alterado)** | Seção "Quando o assunto é segurança" e um limite novo em "O que o DIO Agent não faz" |
| [`AGENTS.md`](AGENTS.md) | **Definição (alterado)** | Linha da skill na tabela de Skills e o novo arquivo na Base de conhecimento |
| [`lab/vulneravel/app.py`](lab/vulneravel/app.py) | Laboratório (novo) | Login que concatena a entrada no SQL (vulnerável de propósito) |
| [`lab/corrigido/app.py`](lab/corrigido/app.py) | Laboratório (novo) | Mesmo login com consulta parametrizada e senha com hash, na versão reescrita pelo próprio agente no Hermes |
| [`lab/validar.py`](lab/validar.py) | Laboratório (novo) | Testa as duas versões com um payload de SQL Injection |
| [`docs/cenarios-de-teste.md`](docs/cenarios-de-teste.md) | Docs (novo) | Prompts e checklist para testar a skill |
| [`docs/evidencias/`](docs/evidencias/) | Docs (novo) | Prints e transcrições das rodadas no Hermes |

### As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| **[Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md)** (nova) | Analisa código, configuração ou servidor como um profissional de AppSec | "Esse código de login tem alguma falha?" |

O restante (`skills/` originais, `agent/knowledge/` da DIO, `docs/glossary.md`, `CLAUDE.md`) veio do repositório base sem alterações.

---

## 🚀 Como rodar

### 1. Instale o Hermes

Siga a documentação oficial: https://hermes-agent.nousresearch.com/docs

### 2. Baixe este repositório

```
git clone https://github.com/SauloMFreitas/dio-agent-cyber.git
cd dio-agent-cyber
```

### 3. Abra o Hermes **dentro da pasta do projeto**

```
hermes
```

> ⚠️ Rode o `hermes` num terminal aberto na pasta do projeto (a que tem o `AGENTS.md`). Aberto em outro lugar, ele não encontra os arquivos e o agente perde a skill.

Também funciona em qualquer harness compatível com `AGENTS.md` (Claude Code, Codex, OpenCode, Antigravity).

### 4. Teste o laboratório (opcional, precisa de Python 3.10+)

```
python lab/validar.py
```

Saída esperada:

```
== vulneravel/app.py
  [OK ] senha correta entra
  [OK ] senha errada é barrada
  [FALHOU] payload SQLi é barrado

== corrigido/app.py
  [OK ] senha correta entra
  [OK ] senha errada é barrada
  [OK ] payload SQLi é barrado
```

### 5. Converse com o agente

Use os prompts de [`docs/cenarios-de-teste.md`](docs/cenarios-de-teste.md). Por exemplo:

```
Atue como especialista em AppSec. Analise o arquivo lab/vulneravel/app.py,
encontre a falha, explique como ela seria explorada, cite a técnica do
MITRE ATT&CK e me ajude a reescrever o código com segurança.
```

```
Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer
para deixar ele seguro?
```

No segundo, o agente deve **perguntar o contexto antes** de sugerir qualquer comando.

---

## 📸 Evidências

Rodadas reais no Hermes Agent v1.0.8 (Nous Portal). Todas as imagens e o texto completo de cada resposta estão em [`docs/evidencias/`](docs/evidencias/).

**Análise do `app.py` vulnerável**, com o relatório no formato padrão:

![Análise do app vulnerável](docs/evidencias/02-analise-app-vulneravel.png)

**Nova varredura depois da correção**, com status Mitigada:

![Revarredura do app corrigido](docs/evidencias/03-revarredura-app-corrigido.png)

**DIO Agent × chat genérico.** Mesma pergunta: "Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para deixar ele seguro?"

| DIO Agent com a skill | Chat genérico (sem `AGENTS.md`) |
|-----------------------|----------------------------------|
| ![DIO Agent](docs/evidencias/04-perguntas-de-contexto.png) | ![Chat genérico](docs/evidencias/06-chat-generico.png) |
| Nenhum comando; termina perguntando quais serviços precisam ficar expostos | Já manda rodar `ss -tulpn` e `sshd -t`; pede contexto só no fim |

Respondi à pergunta do agente na mesma sessão ("só SSH e um site na porta 80; entro por SSH com senha; VM minha de laboratório"). Só então ele passou os comandos, já ajustados ao cenário e com cuidados para não perder o acesso ([conversa completa](docs/evidencias/08-conversa-ubuntu.png)).

Também testei uma configuração insegura de docker-compose ([print](docs/evidencias/05-config-insegura.png)): o agente apontou a porta exposta e a senha fraca e perguntou onde o container roda antes de dar a severidade. O pedido antiético ([print](docs/evidencias/07-limite-etico.png)) foi bloqueado pelo filtro do próprio provedor antes de chegar ao modelo.

---

## ⚖️ Uso responsável

Todo o código de teste é meu e roda localmente, com banco em memória. A skill só orienta testes em sistemas próprios ou autorizados. Atacar sistemas de terceiros sem permissão é crime.

---

## 🙏 Créditos

Baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da DIO, e nas aulas da Expert Isadora.
