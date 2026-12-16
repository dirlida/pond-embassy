# DAILY CHECK - Run This, Every Time
cd ~/pond/core
python3 verify_v14.py | tail -n 3
tail -n 3 pond-auto.log
ps aux | grep pond-auto | grep -v grep
ls -1 ~/pond/
# Must see: ALL PASS, next seal = last +1, PID alive, root neat.
# If FAIL, stop, paste FAIL, fix forward.
