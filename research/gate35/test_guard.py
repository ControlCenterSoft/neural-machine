import unittest
from guard import acceptable,parse_sensor_line,supervise
GOOD={'temperature_c':55.,'utilization_percent':20.,'memory_used_mib':300.}
HOT={'temperature_c':69.,'utilization_percent':20.,'memory_used_mib':300.}
BUSY={'temperature_c':55.,'utilization_percent':86.,'memory_used_mib':300.}
class FakeChild:
 pid=123456789
 returncode=0
 def poll(self):return 0
class Tests(unittest.TestCase):
 def test_parse(self):self.assertEqual(parse_sensor_line('55, 20, 300'),GOOD)
 def test_parse_missing(self):
  with self.assertRaises(ValueError):parse_sensor_line('55,20')
 def test_parse_nan(self):
  with self.assertRaises(ValueError):parse_sensor_line('nan,20,300')
 def test_parse_invalid_util(self):
  with self.assertRaises(ValueError):parse_sensor_line('55,101,300')
 def test_threshold_exact(self):self.assertTrue(acceptable({'temperature_c':68.,'utilization_percent':85.}))
 def test_hot(self):self.assertFalse(acceptable(HOT))
 def test_busy(self):self.assertFalse(acceptable(BUSY))
 def test_no_sensor(self):
  def fail():raise FileNotFoundError()
  self.assertEqual(supervise(['echo'],query=fail)['status'],'blocked')
 def test_no_launch_when_hot(self):
  def bad_popen(*a,**kw):raise AssertionError('launched')
  self.assertEqual(supervise(['echo'],query=lambda:HOT,popen=bad_popen)['status'],'blocked')
 def test_no_launch_when_busy(self):self.assertEqual(supervise(['echo'],query=lambda:BUSY)['status'],'blocked')
 def test_no_relax_temp(self):
  with self.assertRaises(ValueError):supervise(['echo'],max_temp=69)
 def test_no_relax_util(self):
  with self.assertRaises(ValueError):supervise(['echo'],max_util=86)
 def test_normal_completion(self):
  r=supervise(['echo'],query=lambda:GOOD,popen=lambda *a,**kw:FakeChild())
  self.assertEqual(r['status'],'completed')
 def test_empty_command(self):
  with self.assertRaises(ValueError):supervise([])
if __name__=='__main__':unittest.main()
