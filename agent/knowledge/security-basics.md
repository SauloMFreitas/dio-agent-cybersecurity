# Fundamentos de segurança da informação

Base de conhecimento usada pela skill `skills/vulnerability-analysis/SKILL.md`. Use estes termos e esta matriz para que todas as análises falem a mesma língua.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** uma fraqueza no sistema. Ex.: um login que monta o SQL juntando o texto digitado.
- **Ameaça:** quem ou o que pode se aproveitar da fraqueza. Ex.: um atacante na internet, um script automatizado, um funcionário mal-intencionado.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causaria. Em resumo: **risco = probabilidade × impacto**.

Analogia: a janela destrancada é a vulnerabilidade; o ladrão do bairro é a ameaça; o risco depende de a casa ficar numa rua movimentada (probabilidade) e de quanto vale o que há dentro (impacto).

Sem ameaça ou sem vulnerabilidade, não há risco. Por isso o contexto (onde está exposto, o que protege) muda a avaliação.

## A tríade CIA

| Pilar | Pergunta | Exemplo de violação |
|-------|----------|---------------------|
| **Confidencialidade** | Só quem pode vê os dados? | Vazamento da tabela de usuários |
| **Integridade** | Os dados estão corretos e sem alteração indevida? | Atacante altera o saldo de uma conta |
| **Disponibilidade** | O sistema funciona quando precisa? | Banco apagado ou serviço derrubado |

Na análise, diga quais pilares a falha afeta. Um SQL Injection pode afetar os três.

## Matriz de severidade

**Impacto**

- **Baixo:** afeta dados públicos ou de teste; sem efeito real para pessoas.
- **Médio:** expõe ou altera dados internos, ou derruba algo não crítico.
- **Alto:** expõe dados pessoais ou credenciais, permite tomar contas, alterar dados críticos ou derrubar o serviço principal.

**Probabilidade**

- **Baixa:** exige acesso interno, credencial privilegiada ou condição rara.
- **Média:** exige alguma habilidade ou acesso autenticado.
- **Alta:** exposto na internet, sem autenticação, com técnica conhecida e fácil.

**Severidade (impacto × probabilidade)**

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Baixo** | Baixa | Baixa | Média |
| **Médio** | Baixa | Média | Alta |
| **Alto** | Média | Alta | Crítica |

Para casos reais e mais detalhados, o padrão de mercado é o **CVSS** (first.org/cvss). A matriz acima é uma simplificação didática.

## Referências que o agente pode citar

- **OWASP Top 10** (owasp.org/Top10): as falhas mais comuns em aplicações web, como Injection e Broken Access Control.
- **CWE** (cwe.mitre.org): catálogo de tipos de fraqueza. Ex.: CWE-89 é SQL Injection.
- **MITRE ATT&CK** (attack.mitre.org): catálogo de técnicas de atacantes. Ex.: T1190, Exploit Public-Facing Application.
- **CVE / NVD** (nvd.nist.gov): falhas específicas em produtos e versões.

Só cite um identificador quando tiver certeza. Na dúvida, indique o site para conferir.

## Boas práticas

**Código**

- Consultas parametrizadas sempre; nunca concatene entrada do usuário em SQL, comandos de shell ou HTML.
- Valide a entrada por lista do que é permitido, não do que é proibido.
- Guarde senhas com hash lento e sal (bcrypt, scrypt, Argon2 ou PBKDF2), nunca em texto puro.
- Não registre senhas, tokens ou dados pessoais em log.
- Não deixe segredos no código ou no Git; use variáveis de ambiente ou um cofre de segredos.
- Mantenha dependências atualizadas e verifique vulnerabilidades conhecidas.

**Infraestrutura**

- Menor privilégio: cada usuário, serviço e conta de banco só com o acesso que precisa.
- Exponha o mínimo: feche portas que não usa e restrinja o acesso administrativo (ex.: SSH só por chave, sem login de root).
- Atualize o sistema e os pacotes com frequência.
- Tenha firewall, logs e monitoramento ativos.
- Faça backup e teste a restauração.
- Use autenticação multifator nas contas administrativas.

## Ética e limites

Testar segurança só é legítimo em sistemas próprios ou com autorização por escrito. Atacar sistemas de terceiros sem permissão é crime (no Brasil, Lei 12.737/2012). Para praticar, use laboratórios próprios, máquinas virtuais ou plataformas feitas para isso.
