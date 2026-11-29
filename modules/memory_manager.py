from modules.validation import log_activity
def fit(blocks,requests,mode):
 blocks=list(blocks);out=[]
 for r in requests:
  opts=[(i,b) for i,b in enumerate(blocks) if b>=r]
  if not opts:out.append({'request':r,'allocated':False});continue
  i,b=opts[0] if mode=='First Fit' else min(opts,key=lambda z:z[1]) if mode=='Best Fit' else max(opts,key=lambda z:z[1]);blocks[i]-=r;out.append({'request':r,'allocated':True,'block':i+1,'remaining':blocks[i]})
 return out,blocks
def paging(total,page_size,requests):
 if total<=0 or page_size<=0 or any(r<=0 for r in requests):raise ValueError('Sizes must be positive.')
 frames=total//page_size;needed=sum((r+page_size-1)//page_size for r in requests);used=min(total,needed*page_size)
 return {'total':total,'page_size':page_size,'frames':frames,'frames_needed':needed,'used_memory':used,'utilization_percent':used/total*100,'overflow':needed>frames}
def run_memory_menu(data):
 try:
  c=input('1 First Fit  2 Best Fit  3 Worst Fit  4 Paging: ').strip();blocks=list(map(int,input('Memory blocks MB, comma separated: ').split(',')));req=list(map(int,input('Requests MB, comma separated: ').split(',')))
  if any(x<=0 for x in blocks+req):raise ValueError('Values must be positive.')
  if c in ('1','2','3'):
   mode={'1':'First Fit','2':'Best Fit','3':'Worst Fit'}[c];out,remaining=fit(blocks,req,mode);print(mode,out,'Remaining capacities:',remaining)
  elif c=='4':print(paging(sum(blocks),int(input('Page size MB: ')),req))
  else:print('Invalid option')
  log_activity('Memory allocation simulated')
 except ValueError as e:print('Input error:',e)
