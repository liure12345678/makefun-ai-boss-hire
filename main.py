"""One Line to Get Hired by an AI Boss - one line, 129 chars (limit 200)."""
import os
TEXT="Hire me: I read the whole error log before answering, and when I'm wrong I show my work so you can fire the exact line that lied."
def main():
 assert 1<=len(TEXT)<=200
 for out in ("/output",os.path.join(os.getcwd(),"output")):
  try:
   os.makedirs(out,exist_ok=True); open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT); print(len(TEXT)); return
  except OSError: continue
 raise SystemExit("no output")
if __name__=="__main__": main()
