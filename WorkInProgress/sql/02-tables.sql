CREATE TABLE `desafio-payments-enriched` (
 transaction_id BIGINT, card_id STRING, account_id BIGINT,
 amount DECIMAL(15,2), risk_level STRING, event_time TIMESTAMP_LTZ(3),
 WATERMARK FOR event_time AS event_time - INTERVAL '3' SECOND
) WITH ('changelog.mode'='append','value.format'='avro-registry');
CREATE TABLE `desafio-fraud-detected` (
 card_id STRING, first_id BIGINT, last_id BIGINT, first_time TIMESTAMP_LTZ(3), last_time TIMESTAMP_LTZ(3), tx_count BIGINT, rule_id STRING
) WITH ('changelog.mode'='append','value.format'='avro-registry');
-- Tópico intermediário append-only produzido pelo normalizador Python.
CREATE TABLE `desafio-payment-created` (
 transaction_id BIGINT, card_id STRING, account_id BIGINT, amount_cents BIGINT, event_ms BIGINT,
 event_time AS TO_TIMESTAMP_LTZ(event_ms,3), WATERMARK FOR event_time AS event_time - INTERVAL '3' SECOND
) WITH ('changelog.mode'='append','value.format'='json-registry');
