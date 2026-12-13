CREATE ROLE cdc_user LOGIN REPLICATION PASSWORD :'cdc_password';
GRANT CONNECT ON DATABASE :DBNAME TO cdc_user;
GRANT USAGE ON SCHEMA public TO cdc_user;
GRANT SELECT ON accounts,transactions TO cdc_user;
