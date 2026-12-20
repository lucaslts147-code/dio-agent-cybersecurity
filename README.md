# GuardAI — Especialização de Cibersegurança para o DIO Agent

Projeto educacional que especializa o [DIO Agent](https://github.com/digitalinnovationone/dio-agent), usando a abordagem de mentoria do Hermes Agent, em fundamentos de segurança da informação e análise defensiva de vulnerabilidades.

> Escopo: estudo e defesa. Analise somente código, aplicações e ambientes próprios ou para os quais exista autorização explícita.

## Objetivo

Ensinar o estudante a pensar como analista: entender o contexto, delimitar autorização e escopo, identificar evidências, explicar riscos, recomendar correções e validar mudanças sem presumir que uma hipótese seja uma vulnerabilidade confirmada.

## O que o repositório contém

- `AGENTS.md`: mantém as seis skills originais documentadas e registra `vulnerability-analysis`.
- `agent/persona.md`: postura de mentor e regras de segurança defensiva.
- `agent/knowledge/security-basics.md`: vulnerabilidade, ameaça, risco, tríade CIA e boas práticas.
- `agent/app.py`: exemplo de autenticação SQLite com consultas parametrizadas e hash PBKDF2 com salt.
- `lab/app_insecure.py` e `lab/app_fixed.py`: exemplos didáticos de revisão e correção de SQL.
- `skills/vulnerability-analysis/SKILL.md`: fluxo de análise, perguntas de contexto, avaliação de risco, mitigação e validação.
- `skills/vulnerability-analysis/README.md`: resumo de uso da skill.
- `tests/test_app.py`: testes locais para login correto, senha incorreta, usuário inexistente e entrada que não deve autenticar.

## Como executar os testes locais

Requer Python 3.10 ou superior. Na raiz do repositório, execute:

```bash
python -m unittest discover -s tests -v
```

Os testes usam SQLite em memória e credenciais fictícias. Eles não acessam rede nem sistemas externos.

## Como usar com Hermes Agent

1. Instale e configure o Hermes conforme a documentação oficial: https://hermes-agent.nousresearch.com/docs
2. Abra a pasta deste projeto no ambiente configurado.
3. Solicite uma revisão de código ou uma avaliação de laboratório próprio/autorizado.
4. Forneça contexto sem compartilhar senhas, tokens, chaves privadas ou dados pessoais.
5. Peça que o agente explique o raciocínio antes de recomendar correções.
6. Depois da correção, solicite uma reavaliação e registre o resultado.

## Exemplo de SQL Injection e mitigação

A versão insegura em `lab/app_insecure.py` representa o risco de concatenar entradas diretamente em uma consulta SQL. A versão corrigida usa parâmetros posicionais. O exemplo de autenticação em `agent/app.py` vai além: consulta o usuário com parâmetro e compara um hash PBKDF2 com salt, sem armazenar a senha em texto puro.

## Validação documentada

O relatório e as capturas fornecidas para esta entrega registram sessões do Hermes Agent v1.0.8, análise de SQL Injection, uma tentativa intermediária de correção que apresentou erro de execução e orientação para parametrização e hashing, além de dois cenários de mentoria sobre servidor Ubuntu.

**Validação adicional registrada:** os quatro testes automatizados em `tests/test_app.py` foram executados localmente com sucesso na etapa anterior. Isso valida o exemplo `agent/app.py`; não equivale a executar novamente o Hermes Agent nem a homologar um servidor Ubuntu.

## Evidências disponíveis no GitHub

As doze capturas válidas do ZIP já estão presentes na pasta `evidence/`. A comparação foi feita pelo conteúdo binário de cada arquivo (hash Git), não apenas pelo nome. Não foram encontradas capturas duplicadas entre o ZIP e o repositório.

| Etapa | Captura |
|---|---|
| Inicialização do Hermes e código inicial | [161652.png](evidence/Captura%20de%20tela%202026-12-20%20161652.png) |
| Análise AppSec | [162215.png](evidence/Captura%20de%20tela%202026-12-20%20162215.png) |
| Verificação do provedor | [162655.png](evidence/Captura%20de%20tela%202026-12-20%20162655.png) |
| Revalidação do código | [163715.png](evidence/Captura%20de%20tela%202026-12-20%20163715.png) |
| Auditoria SQL | [165344.png](evidence/Captura%20de%20tela%202026-12-20%20165344.png) |
| Recomendação de correção | [165412.png](evidence/Captura%20de%20tela%202026-12-20%20165412.png) |
| Base de conhecimento | [173124.png](evidence/Captura%20de%20tela%202026-12-20%20173124.png) |
| Organização das skills | [173144.png](evidence/Captura%20de%20tela%202026-12-20%20173144.png) |
| Documentação da skill | [173155.png](evidence/Captura%20de%20tela%202026-12-20%20173155.png) |
| Atualização do manifesto | [174355.png](evidence/Captura%20de%20tela%202026-12-20%20174355.png) |
| Mentoria: servidor Ubuntu | [174811.png](evidence/Captura%20de%20tela%202026-12-20%20174811.png) |
| Mentoria: laboratório com contexto | [175215.png](evidence/Captura%20de%20tela%202026-12-20%20175215.png) |

O arquivo `173100.png` também aparece na pasta, mas tem apenas 127 bytes e não é uma captura legível; por isso, não foi contado entre as doze evidências válidas.

## Referências técnicas

- [DIO Agent — repositório original](https://github.com/digitalinnovationone/dio-agent)
- [Hermes Agent — documentação](https://hermes-agent.nousresearch.com/docs)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) — referência contextual de alto nível, não uma classificação exclusiva de SQL Injection.

## Estrutura

```
.
├── AGENTS.md
├── README.md
├── agent/
│   ├── app.py
│   ├── persona.md
│   └── knowledge/
│       └── security-basics.md
├── evidence/
├── lab/
│   ├── app_insecure.py
│   └── app_fixed.py
├── skills/
│   └── vulnerability-analysis/
│       ├── README.md
│       └── SKILL.md
└── tests/
    └── test_app.py
```

## Sobre e tópicos do GitHub

Descrição sugerida para o campo **About**:
`Especialização defensiva do DIO Agent com Hermes, focada em mentoria de cibersegurança e análise de vulnerabilidades.`

Tópicos sugeridos: `cybersecurity`, `python`, `hermes-agent`, `vulnerability-analysis`, `security`.
