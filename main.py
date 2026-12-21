import glob, re
p=glob.glob('/input/*')[0]
print(sum(map(int,re.findall(r'took=(\d+)ms',open(p).read()))), file = open(p.replace('in','out'),'w'))