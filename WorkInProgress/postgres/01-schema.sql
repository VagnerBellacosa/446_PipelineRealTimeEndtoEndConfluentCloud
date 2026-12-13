CREATE TABLE customers (customer_id bigint PRIMARY KEY, name text NOT NULL);
CREATE TABLE accounts (account_id bigint PRIMARY KEY, customer_id bigint NOT NULL REFERENCES customers, risk_level text NOT NULL);
CREATE TABLE cards (card_id text PRIMARY KEY, account_id bigint NOT NULL REFERENCES accounts);
CREATE TABLE merchants (merchant_id bigint PRIMARY KEY, name text NOT NULL);
CREATE TABLE transactions (transaction_id bigint PRIMARY KEY, card_id text NOT NULL REFERENCES cards, account_id bigint NOT NULL REFERENCES accounts, merchant_id bigint NOT NULL REFERENCES merchants, amount numeric(15,2) NOT NULL CHECK(amount>0), status text NOT NULL DEFAULT 'APPROVED');
ALTER TABLE accounts REPLICA IDENTITY FULL;
ALTER TABLE transactions REPLICA IDENTITY FULL;
CREATE PUBLICATION bellacosa_pub FOR TABLE accounts, transactions;
