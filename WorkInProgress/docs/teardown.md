# Encerramento
1. Pare o normalizador e consumidor. No console Flink, pare/exclua todos os statements do lab e compute pool dedicado.
2. Exclua o conector CDC; confirme que não está mais rodando. No Postgres, como admin, confira `SELECT slot_name,active FROM pg_replication_slots;` e, somente se inativo e exclusivo do lab, `SELECT pg_drop_replication_slot('bellacosa_slot');`.
3. Exclua tópicos e subjects do laboratório, chaves e service accounts exclusivos. Exclua cluster e ambiente dedicados; remova também o projeto Neon se descartável.
4. Antes de apagar o ambiente, capture listas de conectores e statements vazias. Depois confirme a ausência do cluster/pool e consulte Billing novamente (pode haver atraso de contabilização).
5. Guarde custo real, intervalo UTC, moeda e data de consulta. Não confunda crédito promocional com custo bruto.
