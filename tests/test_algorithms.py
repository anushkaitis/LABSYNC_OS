import unittest
from modules.scheduler import fcfs,sjf,srtf,rr,priority
from modules.memory_manager import fit,paging
from modules.banker import bankers
from modules.disk_scheduler import sstf,movement,scan,cscan
D=[{'process_id':'A','arrival_time':0,'burst_time':5,'priority':2},{'process_id':'B','arrival_time':1,'burst_time':3,'priority':1}]
class AlgorithmsTests(unittest.TestCase):
 def test_schedulers(self):
  for f in [fcfs,sjf,srtf,priority]:self.assertEqual(len(f(D)),2)
  self.assertEqual(len(rr(D,2)),2)
 def test_memory(self):
  out,remain=fit([100,200],[50,250],'Best Fit');self.assertTrue(out[0]['allocated']);self.assertFalse(out[1]['allocated']);self.assertEqual(paging(100,10,[25])['frames_needed'],3)
 def test_banker(self):self.assertTrue(bankers([3,3],[[1,0],[1,1]],[[2,1],[2,2]])['safe'])
 def test_disk(self):
  order=sstf(50,[10,40,80]);self.assertEqual(movement(50,order),110);self.assertEqual(len(scan(50,[10,40,80],100)),3);self.assertEqual(len(cscan(50,[10,40,80],100)),3)
if __name__=='__main__':unittest.main()
