f = open('myfile.text','x')
f.write('hello world')

with open("demofile.txt") as f:
  print(f.read())