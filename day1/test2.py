try:
    with open(r"C:\Users\ADMIN\Desktop\ai-developer-prep\ai-developer-prep\day1\data\notes1.txt",'r') as f:
        print(f.read())
except(FileNotFoundError):
    print("File not found")
