f = input("Enter text to enter to file:")
with open('output.txt','w') as file1:
    file1.write(f + "\n")
    print("Data successfully written to output.txt\n")

g= input("Enter additional text to append:")
with open('output.txt','a') as file1:
    file1.write(g + "\n" )
print("Data successfully appended.\n")

print("Final content of output.txt:")
with open('output.txt','r') as file1:
    for line in file1:
        print(line.strip())
