import re

t = """Data science is a field that uses scientific methods, processes, algorithms and systems to extract knowledge."""

c = re.sub(r'[^a-zA-Z ]','',t)

w = c.split()

f = {}

for i in w:
    if i in f:
        f[i]+=1
    else:
        f[i]=1

s = sorted(f, key=f.get, reverse=True)

summary = " ".join(s[:5])

print("Clean Text:",c)
print("Summary:",summary)