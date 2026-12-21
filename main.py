import re, glob
n, = glob.glob('/input/*')
print(sum(map(int, re.findall(r'took=(\d+)ms', open(n).read()))), file = open(n.replace('in', 'out'), 'w'))