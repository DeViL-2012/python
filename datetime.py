from datetime import datetime
from datetime import date
c=date.today()
now=datetime.now()
b=datetime(2005,10,1,0,0,0)
a=date(2010,10,6)
delta=abs((b-now).days)
delta=abs((b-now))
det=c-a
print(delta)

print(det.days)
print(c)
print(now)

print(delta.total_seconds())

