from copy import deepcopy
from modules.validation import log_activity
def fcfs(ps):
 p=sorted(deepcopy(ps),key=lambda x:(x['arrival_time'],x['process_id']));t=0;rows=[]
 for x in p:
  s=max(t,x['arrival_time']);t=s+x['burst_time'];rows.append(dict(process_id=x['process_id'],start=s,completion=t,waiting=s-x['arrival_time'],turnaround=t-x['arrival_time'],response=s-x['arrival_time']))
 return rows
def _nonpreempt(ps,key):
 p=deepcopy(ps);t=0;done=set();rows=[]
 while len(done)<len(p):
  ready=[x for x in p if x['process_id'] not in done and x['arrival_time']<=t]
  if not ready:t=min(x['arrival_time'] for x in p if x['process_id'] not in done);continue
  x=min(ready,key=lambda z:(key(z),z['arrival_time'],z['process_id']));s=t;t+=x['burst_time'];done.add(x['process_id']);rows.append(dict(process_id=x['process_id'],start=s,completion=t,waiting=s-x['arrival_time'],turnaround=t-x['arrival_time'],response=s-x['arrival_time']))
 return rows
def sjf(ps):return _nonpreempt(ps,lambda x:x['burst_time'])
def priority(ps):return _nonpreempt(ps,lambda x:x.get('priority',999))
def srtf(ps):
 p=deepcopy(ps);rem={x['process_id']:x['burst_time'] for x in p};first={};comp={};t=0;done=set()
 while len(done)<len(p):
  ready=[x for x in p if x['arrival_time']<=t and x['process_id'] not in done and rem[x['process_id']]>0]
  if not ready:t+=1;continue
  x=min(ready,key=lambda z:(rem[z['process_id']],z['arrival_time'],z['process_id']));pid=x['process_id'];first.setdefault(pid,t);rem[pid]-=1;t+=1
  if rem[pid]==0:comp[pid]=t;done.add(pid)
 return [dict(process_id=x['process_id'],start=first[x['process_id']],completion=comp[x['process_id']],waiting=comp[x['process_id']]-x['arrival_time']-x['burst_time'],turnaround=comp[x['process_id']]-x['arrival_time'],response=first[x['process_id']]-x['arrival_time']) for x in p]
def rr(ps,q):
 if q<1:raise ValueError('Quantum must be positive.')
 p=sorted(deepcopy(ps),key=lambda x:(x['arrival_time'],x['process_id']));rem={x['process_id']:x['burst_time'] for x in p};first={};comp={};t=0;queue=[];idx=0
 while len(comp)<len(p):
  while idx<len(p) and p[idx]['arrival_time']<=t:queue.append(p[idx]);idx+=1
  if not queue:t=p[idx]['arrival_time'];continue
  x=queue.pop(0);pid=x['process_id'];first.setdefault(pid,t);run=min(q,rem[pid]);rem[pid]-=run;t+=run
  while idx<len(p) and p[idx]['arrival_time']<=t:queue.append(p[idx]);idx+=1
  if rem[pid]:queue.append(x)
  else:comp[pid]=t
 return [dict(process_id=x['process_id'],start=first[x['process_id']],completion=comp[x['process_id']],waiting=comp[x['process_id']]-x['arrival_time']-x['burst_time'],turnaround=comp[x['process_id']]-x['arrival_time'],response=first[x['process_id']]-x['arrival_time']) for x in p]
def metrics(rows):
 n=len(rows);return {'avg_wait':sum(r['waiting'] for r in rows)/n if n else 0,'avg_turnaround':sum(r['turnaround'] for r in rows)/n if n else 0,'avg_response':sum(r['response'] for r in rows)/n if n else 0,'throughput':n/max([r['completion'] for r in rows]+[1])}
def run_scheduler_menu(data):
 print('FCFS / SJF / SRTF / RR / Priority');name=input('Algorithm: ').strip().upper()
 if name=='RR':rows=rr(data,int(input('Quantum: ')))
 elif name in ('FCFS','SJF','SRTF','PRIORITY'):rows={'FCFS':fcfs,'SJF':sjf,'SRTF':srtf,'PRIORITY':priority}[name](data)
 else:print('Unknown algorithm');return
 print('PID | Start | Finish | Waiting | Turnaround | Response')
 for r in rows:print(f"{r['process_id']} | {r['start']} | {r['completion']} | {r['waiting']} | {r['turnaround']} | {r['response']}")
 print('Metrics:',metrics(rows));log_activity(f'Scheduler {name} executed')
