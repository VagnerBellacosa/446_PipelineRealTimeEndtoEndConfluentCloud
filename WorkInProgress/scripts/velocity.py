from collections import defaultdict,deque

def detect(events):
    """Oracle local: trios não sobrepostos, tempo de evento em segundos."""
    queues=defaultdict(deque);seen=set();alerts=[]
    for e in sorted(events,key=lambda x:x['time']):
        if e['op']!='c' or e['id'] in seen:continue
        seen.add(e['id']);q=queues[e['card']]
        while q and e['time']-q[0]['time']>=60:q.popleft()
        q.append(e)
        if len(q)==3:
            alerts.append((e['card'],q[0]['id'],e['id']));q.clear()
    return alerts
