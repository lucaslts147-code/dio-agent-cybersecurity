# DIO Agent — Especialização em Cibersegurança

Projeto de personalização do [DIO Agent original](https://github.com/digitalinnovationone/dio-agent) para apoiar estudos de segurança de aplicações e análise defensiva de vulnerabilidades.

> Este repositório é uma extensão educacional. Os testes devem ocorrer somente em aplicações próprias ou ambientes de laboratório autorizados.

## Objetivo

Adicionar ao mentor DIO uma skill de análise de vulnerabilidades, uma base de conhecimento de segurança e orientações para que o agente faça perguntas de contexto antes de sugerir verificações ou correções.

## O que foi acrescentado

- `skills/vulnerability-analysis/SKILL.md`: fluxo de análise defensiva, perguntas de contexto, avaliação de impacto, probabilidade e severidade, evidências e correção.
- `skills/vulnerability-analysis/README.md`: documentação da nova skill.
- `agent/knowledge/security-basics.md`: conceitos de vulnerabilidade, ameaça, risco, tríade CIA e boas práticas.
- `agent/persona.md`: seção adicional sobre postura em cibersegurança.
- `AGENTS.md`: registro da nova skill na tabela de roteamento.
- `lab/app_insecure.py` e `lab/app_fixed.py`: exemplos didáticos de consulta SQL insegura e sua correção com parâmetros.

## Como usar

1. Instale e configure um harness compatível com `AGENTS.md`, como Hermes, seguindo a documentação oficial: https://hermes-agent.nousresearch.com/docs
2. Clone este repositório e abra a pasta do projeto no harness.
3. Peça ao agente uma análise de segurança de um código ou sistema de laboratório que você controla.
4. Responda às perguntas de contexto. O agente deve identificar limites de autorização e escopo antes de sugerir verificações.
5. Após aplicar uma correção, solicite uma nova revisão para verificar se o problema foi tratado.

## Exemplo didático: SQL

Os arquivos em `lab/` mostram a diferença entre montar uma consulta por concatenação de texto e usar parâmetros. Eles são exemplos de código para leitura e revisão; não incluem instruções para atacar sistemas reais.

Uma análise responsável deve:
- confirmar propriedade ou autorização e escopo;
- identificar o componente e o comportamento observado;
- explicar causa, impacto e condições relevantes;
- classificar impacto e probabilidade, justificando a severidade;
- recomendar correção e validação em ambiente controlado;
- registrar limitações e incertezas.

## MITRE ATT&CK e classificação

A skill orienta o agente a consultar a matriz MITRE ATT&CK quando houver contexto suficiente e a não inventar mapeamentos. A técnica T1190 (Exploit Public-Facing Application) é uma referência de alto nível para exploração de aplicações expostas; não é uma classificação exclusiva de SQL injection. Para descrever a fraqueza de consulta SQL, considere também CWE-89 e a terminologia OWASP, deixando clara a diferença entre fraqueza, vulnerabilidade e técnica de ataque.

Referências:
- MITRE ATT&CK: https://attack.mitre.org/techniques/T1190/
- CWE-89: https://cwe.mitre.org/data/definitions/89.html
- OWASP SQL Injection Prevention: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html

## Evidências da atividade

As capturas de tela e os resultados reais de execução devem ser adicionados pelo estudante em `evidence/`. Nenhuma captura ou resultado de teste é declarado como realizado neste repositório. Inclua evidências somente depois de executar os passos no seu próprio ambiente.

## Estrutura

```
.
├── AGENTS.md
├── README.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       └── security-basics.md
├── lab/
│   ├── app_insecure.py
│   └── app_fixed.py
└── skills/
    └── vulnerability-analysis/
        ├── README.md
        └── SKILL.md
```

## Projeto-base

O DIO Agent original e suas demais skills estão no repositório oficial: https://github.com/digitalinnovationone/dio-agent. Esta entrega documenta e implementa os arquivos específicos da especialização; para acompanhar o projeto-base integral, consulte o repositório oficial.

