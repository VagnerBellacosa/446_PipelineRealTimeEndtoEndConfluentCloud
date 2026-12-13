INSERT INTO `desafio-fraud-detected`
SELECT card_id,first_id,last_id,first_time,last_time,tx_count,'RULE_VELOCITY'
FROM `desafio-payments-enriched` MATCH_RECOGNIZE (
 PARTITION BY card_id ORDER BY event_time
 MEASURES FIRST(T.transaction_id) AS first_id, LAST(T.transaction_id) AS last_id,
 FIRST(T.event_time) AS first_time,LAST(T.event_time) AS last_time, COUNT(T.transaction_id) AS tx_count
 ONE ROW PER MATCH AFTER MATCH SKIP PAST LAST ROW
 PATTERN (T{3}) WITHIN INTERVAL '60' SECOND
 DEFINE T AS T.amount > 0
);
