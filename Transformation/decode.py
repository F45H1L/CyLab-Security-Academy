with open("enc", "r", encoding="utf-8") as f:
    data = f.read()

flag = ""

for char in data:
    value = ord(char)

    first = value >> 8
    second = value & 0xFF

    flag += chr(first) + chr(second)

print(flag)