def bankers(av,alloc,maximum):
 if len(alloc)!=len(maximum) or any(len(row)!=len(av) for row in alloc+maximum):raise ValueError('Matrix dimensions mismatch.')
 need=[[maximum[i][j]-alloc[i][j] for j in range(len(av))] for i in range(len(alloc))]
 if any(v<0 for row in need for v in row):raise ValueError('Allocation exceeds maximum claim.')
 work=list(av);finish=[False]*len(alloc);seq=[]
 while True:
  progress=False
  for i in range(len(finish)):
   if not finish[i] and all(need[i][j]<=work[j] for j in range(len(work))):work=[work[j]+alloc[i][j] for j in range(len(work))];finish[i]=True;seq.append(i);progress=True
  if not progress:break
 return {'safe':all(finish),'sequence':seq if all(finish) else [],'need':need}
def run_banker_menu():
 try:
  n=int(input('Processes: '));m=int(input('Resource types: '));av=list(map(int,input(f'Available vector ({m}): ').split()))
  if n<1 or m<1 or len(av)!=m:raise ValueError('Invalid dimensions/vector.')
  alloc=[];maxm=[]
  for i in range(n):
   a=list(map(int,input(f'Allocation P{i} ({m}): ').split()));mx=list(map(int,input(f'Maximum P{i} ({m}): ').split()));alloc.append(a);maxm.append(mx)
  r=bankers(av,alloc,maxm);print('Need matrix:',r['need']);print('SAFE sequence:', ' -> '.join('P'+str(i) for i in r['sequence']) if r['safe'] else 'UNSAFE state')
 except ValueError as e:print('Input error:',e)
