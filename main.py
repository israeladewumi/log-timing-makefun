import glob, re
n, = glob.glob('/input/*')
print(sum(map(int,re.findall(r'took=(\d+)ms',open(p).read()))), file = open(p.replace('in','out'),'w'))