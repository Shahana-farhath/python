filename="example.txt"
with open(filename,'r') as f:
    lines=f.readlines()
for line in lines:
    print(line.strip())