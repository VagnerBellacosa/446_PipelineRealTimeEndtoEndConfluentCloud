import os,json,urllib.request,base64
from pathlib import Path
root=Path(__file__).resolve().parents[1]
subject='desafio-contract-lab-value'
def call(method,path,body):
    auth=base64.b64encode((os.environ['SR_KEY']+':'+os.environ['SR_SECRET']).encode()).decode()
    req=urllib.request.Request(os.environ['SR_URL'].rstrip('/')+path,json.dumps(body).encode(),{'Authorization':'Basic '+auth,'Content-Type':'application/vnd.schemaregistry.v1+json'},method=method)
    with urllib.request.urlopen(req) as r:return json.load(r)
def schema(n):return {'schema':(root/'schemas'/n).read_text(),'schemaType':'AVRO'}
call('PUT','/config/'+subject,{'compatibility':'BACKWARD'})
print('registered',call('POST','/subjects/'+subject+'/versions',schema('payment-v1.avsc')))
for name,expected in [('payment-v2-compatible.avsc',True),('payment-v2-incompatible.avsc',False)]:
    result=call('POST','/compatibility/subjects/'+subject+'/versions/latest',schema(name));print(name,result);assert result['is_compatible']==expected
