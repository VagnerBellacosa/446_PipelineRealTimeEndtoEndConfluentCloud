-- Execute como statement persistente, após conferir PK e watermark da dimensão.
SET 'sql.tables.scan.idle-timeout' = '5s';
INSERT INTO `desafio-payments-enriched`
SELECT p.transaction_id,p.card_id,p.account_id,CAST(p.amount_cents / 100.00 AS DECIMAL(15,2)),a.risk_level,p.event_time
FROM `desafio-payment-created` p
LEFT JOIN `desafio.public.accounts` FOR SYSTEM_TIME AS OF p.event_time AS a
ON p.account_id=a.account_id;
