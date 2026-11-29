def fcfs(h,r):return list(r)
def sstf(h,r):
 p=list(r);order=[]
 while p:x=min(p,key=lambda v:abs(v-h));p.remove(x);order.append(x);h=x
 return order
def scan(h,r,size,direction='right'):
 if size<=0 or not 0<=h<size:raise ValueError('Invalid disk/head.')
 l=sorted(x for x in r if x<h);right=sorted(x for x in r if x>=h)
 return right+l[::-1] if direction=='right' else l[::-1]+right if direction=='left' else (_ for _ in ()).throw(ValueError('Direction left/right required'))
def cscan(h,r,size,direction='right'):
 if size<=0 or not 0<=h<size:raise ValueError('Invalid disk/head.')
 l=sorted(x for x in r if x<h);right=sorted(x for x in r if x>=h)
 return right+l if direction=='right' else l[::-1]+right[::-1] if direction=='left' else (_ for _ in ()).throw(ValueError('Direction left/right required'))
def movement(h,order):
 total=0
 for x in order:total+=abs(x-h);h=x
 return total
def run_disk_menu(data):
 try:
  h=int(input('Initial head: '));size=int(input('Disk cylinders (e.g. 200): '));r=list(map(int,input('Requests comma-separated: ').split(',')))
  if any(x<0 or x>=size for x in r):raise ValueError('Requests outside disk bounds.')
  c=input('1 FCFS 2 SSTF 3 SCAN 4 C-SCAN: ').strip()
  if c=='1':order=fcfs(h,r)
  elif c=='2':order=sstf(h,r)
  elif c in ('3','4'):
   d=input('Direction left/right: ').strip().lower();order=scan(h,r,size,d) if c=='3' else cscan(h,r,size,d)
  else:print('Invalid selection');return
  print('Service order:',order,'| Movement:',movement(h,order))
 except ValueError as e:print('Input error:',e)
