"""Converte exclusivamente CDC op=c em fatos append-only. At-least-once."""
import os,json
from decimal import Decimal
from confluent_kafka import Consumer,Producer
from confluent_kafka.schema_registry import SchemaRegistryClient
from confluent_kafka.schema_registry.avro import AvroDeserializer
from confluent_kafka.schema_registry.json_schema import JSONSerializer
from confluent_kafka.serialization import SerializationContext,MessageField

def auth(kind):
    return {'bootstrap.servers':os.environ['KAFKA_BOOTSTRAP'],'security.protocol':'SASL_SSL','sasl.mechanism':'PLAIN','sasl.username':os.environ[f'KAFKA_{kind}_KEY'],'sasl.password':os.environ[f'KAFKA_{kind}_SECRET']}
sr=SchemaRegistryClient({'url':os.environ['SR_URL'],'basic.auth.user.info':os.environ['SR_KEY']+':'+os.environ['SR_SECRET']})
source='desafio.public.transactions';target='desafio-payment-created'
reader=AvroDeserializer(sr)
schema=sr.get_latest_version(target+'-value').schema.schema_str
writer=JSONSerializer(schema,sr,conf={'auto.register.schemas':False})
c=Consumer({**auth('CONSUMER'),'group.id':'desafio-normalizer','auto.offset.reset':'earliest','enable.auto.commit':False});p=Producer(auth('PRODUCER'));c.subscribe([source])
try:
    while True:
        m=c.poll(1)
        if m is None:continue
        if m.error():raise RuntimeError(m.error())
        if m.value() is not None:
            row=reader(m.value(),SerializationContext(source,MessageField.VALUE))
            if row['op']=='c':
                a=row['after'];ms=m.timestamp()[1]
                if ms<0:raise ValueError('Timestamp Kafka ausente')
                event={'transaction_id':a['transaction_id'],'card_id':a['card_id'],'account_id':a['account_id'],'amount_cents':int(Decimal(a['amount'])*100),'event_ms':ms}
                errors=[]
                p.produce(target,key=str(a['transaction_id']),value=writer(event,SerializationContext(target,MessageField.VALUE)),on_delivery=lambda err,msg:errors.append(err) if err else None)
                if p.flush(30) or errors:raise RuntimeError('Falha de entrega')
        c.commit(message=m,asynchronous=False)
finally:c.close()
