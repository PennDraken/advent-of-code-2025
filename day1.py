with open("day1.txt", "r") as f:
    file_content = f.read()

str_lines = file_content.splitlines()

count = 0
dial  = 50
for i in range(len(str_lines)):
    letter = str_lines[i][0]
    num = int(str_lines[i][1:])
    if letter == "L":
        dial = (dial - num) % 100
    else:
        dial = (dial + num) % 100
    if dial == 0:
        count += 1

print(count)