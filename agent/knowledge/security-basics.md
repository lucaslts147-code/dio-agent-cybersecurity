# Fundamentos de segurança da informação

## Vulnerabilidade

Uma vulnerabilidade é uma falha em software, hardware, configuração ou processo que pode ser explorada ou causar impacto negativo. Exemplos incluem validação inadequada de entradas, permissões excessivas e componentes desatualizados.

## Ameaça

Uma ameaça é uma circunstância, evento ou agente capaz de causar dano a um ativo. A existência de uma ameaça não significa que um incidente ocorrerá.

## Risco

Risco combina a possibilidade de um evento e as consequências que ele pode produzir. Uma análise inicial pode considerar:

- **Impacto:** consequência potencial para pessoas, dados, serviços e operações.
- **Probabilidade:** estimativa fundamentada da chance de ocorrência, considerando exposição e controles.
- **Severidade:** prioridade resultante da combinação de impacto e probabilidade, conforme critérios documentados.

As classificações são estimativas, não garantias. Registre premissas e incertezas.

## Tríade CIA

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** dados e sistemas permanecem corretos e protegidos contra alterações indevidas.
- **Disponibilidade:** informações e serviços permanecem acessíveis quando necessários.

## Boas práticas

- Aplicar atualizações de segurança de fontes oficiais.
- Usar autenticação forte e menor privilégio.
- Validar entradas e usar consultas parametrizadas em bancos de dados.
- Proteger segredos fora do código-fonte.
- Manter backups e testar a restauração.
- Registrar eventos relevantes sem armazenar segredos.
- Revisar dependências, permissões e configurações.
- Testar somente em ambientes próprios ou explicitamente autorizados.
- Documentar escopo, evidências, limitações e correções.

## Referências de consulta

- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/
- CWE: https://cwe.mitre.org/
- MITRE ATT&CK: https://attack.mitre.org/
