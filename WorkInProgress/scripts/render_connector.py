import os,json,re
from pathlib import Path
p=Path(__file__).resolve().parents[1]
def resolve(x):
    return re.sub(r'\$\{([A-Z_]+)\}',lambda m:os.environ[m.group(1)],x) if isinstance(x,str) else x
cfg={k:resolve(v) for k,v in json.loads((p/'connectors/cdc.json').read_text()).items()}
out=p/'connectors/cdc.local.json'
fd=os.open(out,os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o600)
with os.fdopen(fd,'w') as f:json.dump(cfg,f,indent=2)
print('Configuracao local gerada (nao versionar).')
