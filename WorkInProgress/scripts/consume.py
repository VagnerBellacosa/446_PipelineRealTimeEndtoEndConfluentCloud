import os,sqlite3,json
from confluent_kafka import Consumer
from confluent_kafka.schema_registry import SchemaRegistryClient
from confluent_kafka.schema_registry.avro import AvroDeserializer
from confluent_kafka.serialization import SerializationContext,MessageField
sr=SchemaRegistryClient({'url':os.environ['SR_URL'],'basic.auth.user.info':os.environ['SR_KEY']+':'+os.environ['SR_SECRET']})
read=AvroDeserializer(sr);topic='desafio-fraud-detected'
c=Consumer({'bootstrap.servers':os.environ['KAFKA_BOOTSTRAP'],'security.protocol':'SASL_SSL','sasl.mechanism':'PLAIN','sasl.username':os.environ['KAFKA_CONSUMER_KEY'],'sasl.password':os.environ['KAFKA_CONSUMER_SECRET'],'group.id':'desafio-alerts','auto.offset.reset':'earliest','enable.auto.commit':False})
db=sqlite3.connect('alerts.db');db.execute('CREATE TABLE IF NOT EXISTS alerts (id TEXT PRIMARY KEY, payload TEXT NOT NULL)');c.subscribe([topic])
try:
    while True:
        m=c.poll(1)
        if m is None:continue
        if m.error():raise RuntimeError(m.error())
        if m.value() is not None:
            a=read(m.value(),SerializationContext(topic,MessageField.VALUE));key=f"{a['rule_id']}:{a['card_id']}:{a['first_id']}:{a['last_id']}";payload=json.dumps(a,default=str)
            cur=db.execute('INSERT OR IGNORE INTO alerts VALUES (?,?)',(key,payload));db.commit()
            if cur.rowcount:print(payload,flush=True)
        c.commit(message=m,asynchronous=False)
finally:c.close();db.close()
