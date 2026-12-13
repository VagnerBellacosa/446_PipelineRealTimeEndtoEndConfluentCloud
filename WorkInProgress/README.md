# Bellacosa Real-Time Banking Fraud Detection
**Autor: Vagner Renato Bellacosa | DIO — IBM Confluent**

Pipeline didático PostgreSQL → Debezium → Kafka/Schema Registry → normalizador → Flink SQL → alerta → consumidor SQLite. Dados totalmente sintéticos. Alerta é indício, não confirmação de fraude.

## Estado da entrega
Código preparado; testes unitários locais executados (veja evidencias/testes-locais.txt). Cloud, custo e evidências de integração ainda pendentes: não há acesso a uma conta provisionada. Este repositório não afirma que o pipeline já rodou na nuvem.

## Execução
Pré-requisitos: conta Confluent Cloud, Neon/Postgres com replicação lógica, Python 3.11+, psql, Bash (WSL no Windows), acesso à internet. Use ambiente descartável. Crie `.env` a partir de `.env.example`, nunca publique o original. Siga [provisionamento](docs/cloud.md) na ordem. `setup.sh` inicializa banco e testa schema, não cria recursos Cloud automaticamente. Execute uma vez em banco vazio.

```bash
cp .env.example .env
# preencha os valores e provisione identidades/cluster conforme docs/cloud.md
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
bash setup.sh
# depois de conector ativo e tabelas/statements Flink criados:
set -a; source .env; set +a
python scripts/normalize.py
```
Em outro terminal, ative venv e carregue .env da mesma maneira; rode `python scripts/consume.py`. Em terceiro terminal carregue .env e rode `psql "$PG_ADMIN_URL" -v ON_ERROR_STOP=1 -f postgres/04-demo.sql`. IDs 900001–900003 são o trio de teste (CARD-320). Execute uma vez; para repetir use IDs inéditos e cartão de teste distinto ou recrie o lab. Esperado: alerta RULE_VELOCITY, não uma evidência real. `python -m unittest discover -s tests -v` testa a regra isolada.

## Cinco camadas
1. Fundação: identidades separadas, menor privilégio, TLS, ambiente dedicado. Evidência pendente: ACLs e IDs sem secrets.
2. Contrato: Avro decimal(15,2), evolução BACKWARD. Campo novo com default é compatível. Remover campo obrigatório por si só pode ser compatível em BACKWARD; nosso teste inválido remove card_id e adiciona channel obrigatório sem default, sendo este último o motivo da rejeição. O teste de contrato usa subject independente do envelope CDC. Evidência: saída real de scripts/schema_test.py.
3. Ingestão: seed determinístico (200 clientes, 240 contas, 320 cartões, 60 lojistas, 2000 transações); PostgreSQL WAL, Debezium, c/u/d/r e tombstone. CDC evita polling integral. Snapshot não é pagamento novo. Evidência pendente: envelopes e status do conector.
4. Processamento: normalizador entrega apenas op=c, com centavos inteiros; Flink faz join temporal por account_id e reconhece três compras em menos de 60s, sem sobreposição. A janela usa timestamp Kafka (tempo de ingestão), não horário original da compra. Watermark de 3s e idle timeout de 5s. A regra não alerta cada trio sobreposto; uma política de produção pode exigir outra semântica. Evidência pendente: trio e alerta reais.
5. Operação: capture pico de received_bytes e lag por grupo, estado dos statements, custo bruto e líquido, ACLs. Reduza tempo ativo e capacidade do compute pool; encerre recursos ociosos. Custo real não medido.

## Confiabilidade
| Trecho | Garantia/limitação |
|---|---|
| Postgres → CDC | WAL e slot; monitore retenção e recuperação |
| CDC → Kafka | Pode repetir eventos conforme configuração/falha |
| Normalizador → Kafka | At-least-once: crash entre publish e commit pode repetir fato e provocar falso alerta; em produção use transação Kafka + offsets ou deduplicação por transaction_id antes da regra |
| Flink | Checkpoints gerenciados; eventos atrasados podem não entrar na regra |
| Consumer → SQLite | Chave única por regra/cartão/primeiro/último ID; commit Kafka após persistência |

## Encerramento
`bash teardown.sh` apresenta checklist e remove configuração local sensível; exclusão Cloud é manual e confirmada. Veja [teardown](docs/teardown.md). Registre custo e evidências reais no README antes da submissão.

## Referências
- [Modelo DIO](https://hermes.dio.me/files/assets/e1438041-4957-48a9-b25d-f548ed80e1f5.pdf)
- [Conector CDC V2](https://docs.confluent.io/cloud/current/connectors/cc-postgresql-cdc-source-v2-debezium/cc-postgresql-cdc-source-v2-debezium.html)
- [Flink pattern recognition](https://docs.confluent.io/cloud/current/flink/reference/queries/match_recognize.html)
- [Temporal joins](https://docs.confluent.io/cloud/current/flink/reference/queries/joins.html)
- [Blog Bellacosa Mainframe](https://eljefemidnightlunch.blogspot.com/)
