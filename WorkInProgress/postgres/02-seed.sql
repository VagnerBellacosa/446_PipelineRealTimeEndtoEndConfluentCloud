INSERT INTO customers SELECT i, 'Cliente sintetico '||i FROM generate_series(1,200) i;
INSERT INTO accounts SELECT i, 1+(i-1)%200, CASE WHEN i%10=0 THEN 'HIGH' ELSE 'LOW' END FROM generate_series(1,240) i;
INSERT INTO cards SELECT 'CARD-'||i, 1+(i-1)%240 FROM generate_series(1,320) i;
INSERT INTO merchants SELECT i,'Loja sintetica '||i FROM generate_series(1,60) i;
INSERT INTO transactions SELECT i,'CARD-'||(1+(i-1)%319),1+((i-1)%319)%240,1+(i-1)%60, (1000+((i*42)%90000))::numeric/100,'APPROVED' FROM generate_series(1,2000) i;
SELECT (SELECT count(*) FROM customers) customers,(SELECT count(*) FROM accounts) accounts,(SELECT count(*) FROM cards) cards,(SELECT count(*) FROM merchants) merchants,(SELECT count(*) FROM transactions) transactions;
