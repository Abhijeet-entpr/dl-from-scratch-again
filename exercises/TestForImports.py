from utils.stats import RunningStats, Timer
import sys

print(sys.path)
obj = RunningStats()
obj.update(1.0)
obj.update(2.0)
obj.update(3.0)
obj.update(3089.0)

print(obj)


