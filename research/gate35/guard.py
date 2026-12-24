"""Gate35 fail-closed GPU benchmark supervisor. Does not alter GPU settings."""
import argparse,json,math,os,signal,subprocess,sys,time
from pathlib import Path
MAX_TEMP_C=68.
MAX_UTIL_PERCENT=85.
def parse_sensor_line(line):
 fields=[v.strip() for v in line.strip().split(',')]
 if len(fields)!=3:raise ValueError('expected temperature, utilization, memory_used')
 try:temp,util,mem=map(float,fields)
 except ValueError as exc:raise ValueError('invalid GPU sensor values') from exc
 if not all(math.isfinite(v) for v in (temp,util,mem)):raise ValueError('nonfinite sensor')
 if not (-20<=temp<=120 and 0<=util<=100 and mem>=0):raise ValueError('implausible sensor')
 return {'temperature_c':temp,'utilization_percent':util,'memory_used_mib':mem}
def sensor_query():
 cmd=['nvidia-smi','--query-gpu=temperature.gpu,utilization.gpu,memory.used','--format=csv,noheader,nounits','--id=0']
 result=subprocess.run(cmd,capture_output=True,text=True,timeout=5,check=True)
 lines=result.stdout.strip().splitlines()
 if len(lines)!=1:raise ValueError('expected one GPU sensor row')
 return parse_sensor_line(lines[0])
def acceptable(reading,max_temp=MAX_TEMP_C,max_util=MAX_UTIL_PERCENT):
 return reading['temperature_c']<=max_temp and reading['utilization_percent']<=max_util
def supervise(command,query=sensor_query,max_temp=MAX_TEMP_C,max_util=MAX_UTIL_PERCENT,
              poll_seconds=.1,max_seconds=30,popen=subprocess.Popen,sleeper=time.sleep,clock=time.monotonic):
 if not command or not isinstance(command,list) or any(not isinstance(x,str) for x in command):raise ValueError('invalid command')
 if not (0<poll_seconds<=1 and 0<max_seconds<=120):raise ValueError('invalid time limits')
 if not (0<max_temp<=68 and 0<max_util<=85):raise ValueError('cannot relax safety caps')
 readings=[]
 try:
  initial=query();readings.append(initial)
 except Exception as exc:return {'status':'blocked','reason':'sensor unavailable: '+type(exc).__name__,'readings':readings}
 if not acceptable(initial,max_temp,max_util):return {'status':'blocked','reason':'unsafe preflight','readings':readings}
 try:child=popen(command,start_new_session=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 except Exception as exc:return {'status':'blocked','reason':'cannot launch: '+type(exc).__name__,'readings':readings}
 started=clock()
 try:
  while True:
   if child.poll() is not None:
    code=child.returncode
    return {'status':'completed' if code==0 else 'failed','exit_code':code,'readings':readings}
   if clock()-started>max_seconds:return {'status':'aborted','reason':'time limit','readings':readings}
   try:reading=query();readings.append(reading)
   except Exception as exc:return {'status':'aborted','reason':'sensor lost: '+type(exc).__name__,'readings':readings}
   if not acceptable(reading,max_temp,max_util):return {'status':'aborted','reason':'thermal or utilization threshold','readings':readings}
   sleeper(poll_seconds)
 finally:
  if child.poll() is None:
   try:os.killpg(child.pid,signal.SIGKILL)
   except (ProcessLookupError,PermissionError):child.kill()
   child.wait(timeout=5)
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',required=True);p.add_argument('--probe',required=True)
 p.add_argument('--mib',type=int,default=8);p.add_argument('--repeats',type=int,default=3);a=p.parse_args()
 if not (1<=a.mib<=64 and 1<=a.repeats<=20):p.error('bounds exceeded')
 output=Path(a.out).absolute();probe=Path(a.probe).resolve(strict=True)
 sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'gate37'))
 from freshness import validate_new_output_path,validate_fresh_output
 try:validate_new_output_path(output)
 except (ValueError,FileExistsError) as exc:
  print(json.dumps({'status':'blocked','reason':'unsafe output path: '+type(exc).__name__}))
  raise SystemExit(2)
 started_ns=time.time_ns()
 cmd=[sys.executable,str(probe),'--mib',str(a.mib),'--repeats',str(a.repeats),'--out',str(output)]
 report=supervise(cmd)
 if report['status']=='completed':
  sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'gate36'))
  from acceptance import verify_gpu_artifact
  try:
   validate_fresh_output(output,started_ns)
   verified=verify_gpu_artifact(output)
   report['artifact_verified']=True
   report['gpu_name']=verified['gpu_name']
  except Exception as exc:
   report['status']='rejected'
   report['reason']='GPU result not verified: '+type(exc).__name__
   report['artifact_verified']=False
 output.with_name(output.name+'.guard.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report,indent=2))
 if report['status']!='completed':raise SystemExit(2)
if __name__=='__main__':main()
