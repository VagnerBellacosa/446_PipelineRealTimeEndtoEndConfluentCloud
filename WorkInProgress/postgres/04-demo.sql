-- Execute depois de snapshot e statements ativos. CARD-320 reservado ao teste.
INSERT INTO transactions VALUES (900001,'CARD-320',80,1,100.00,'APPROVED');
SELECT pg_sleep(5);
INSERT INTO transactions VALUES (900002,'CARD-320',80,2,200.00,'APPROVED');
SELECT pg_sleep(5);
INSERT INTO transactions VALUES (900003,'CARD-320',80,3,300.00,'APPROVED');
SELECT pg_sleep(5);
UPDATE transactions SET status='REVIEW' WHERE transaction_id=900003;
DELETE FROM transactions WHERE transaction_id=900002;
-- Avança o relógio do fluxo após a última compra (watermark).
SELECT pg_sleep(10);
INSERT INTO transactions VALUES (900004,'CARD-319',79,1,10.00,'APPROVED');
