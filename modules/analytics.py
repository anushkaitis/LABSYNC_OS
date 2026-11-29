from modules.scheduler import fcfs,sjf,srtf,rr,priority,metrics
from modules.validation import ensure_dirs,log_activity
def run_analytics(data):
 try:
  q=int(input('Round Robin quantum [3]: ') or '3');alg={'FCFS':fcfs,'SJF':sjf,'SRTF':srtf,'RR':lambda p:rr(p,q),'Priority':priority};results={k:metrics(f(data)) for k,f in alg.items()}
  print(f"{'Algorithm':<10} {'Wait':>8} {'Turn':>8} {'Response':>8} {'Throughput':>10}")
  for k,m in results.items():print(f"{k:<10} {m['avg_wait']:>8.2f} {m['avg_turnaround']:>8.2f} {m['avg_response']:>8.2f} {m['throughput']:>10.3f}")
  ensure_dirs()
  try:
   import matplotlib.pyplot as plt
   for metric,title in [('avg_wait','Average Waiting Time'),('avg_turnaround','Average Turnaround Time'),('avg_response','Average Response Time'),('throughput','Throughput')]:
    plt.figure();plt.bar(list(results),[results[k][metric] for k in results]);plt.title(title);plt.xlabel('Algorithm');plt.ylabel(title);plt.tight_layout();plt.savefig(f'results/charts/{metric}.png');plt.close()
   print('Charts saved in results/charts')
  except ImportError:print('Install matplotlib for chart generation.')
  best=min(results,key=lambda k:results[k]['avg_wait']);print('Observation: lowest mean waiting time in this dataset:',best);log_activity('Performance comparison generated')
 except ValueError as e:print('Input error:',e)
