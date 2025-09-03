
with open('sample.txt','w') as file1:
    file1.write('Reading file content:\nLine 1:This is a sample txt file.\nLine 2:It contains multiple lines.')

filename='sample.txt'
try:
    with open(filename,'r') as file2:
        for line in file2:
            print(line.strip())
except FileNotFoundError:
    print(f'Error: The file {filename} was not found')