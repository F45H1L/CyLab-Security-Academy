# Transformation – picoCTF 2021

**Category:** Reverse Engineering  
**Difficulty:** Easy  
**Author:** madStacks

## Challenge Description

The challenge provides an encoded file named `enc` and the following Python expression:

```python
''.join([chr((ord(flag[i]) << 8) + ord(flag[i + 1])) for i in range(0, len(flag), 2)])
```

The objective is to reverse this transformation and recover the original flag.

## Step 1: Understand the Transformation

The given expression takes two characters at a time and combines their ASCII values into a single Unicode character.

For example:

```python
ord('p') = 112
ord('i') = 105
```

The expression:

```python
(112 << 8) + 105
```

Produces:

```text
28777
```

The `chr()` function converts this value into a Unicode character.

Therefore, two original characters are packed into one encoded character.

## Step 2: Understand the Encoding

The transformation uses the same byte order as UTF-16 Big Endian (UTF-16BE).

Each encoded character represents two bytes:

- Higher 8 bits: First original character.
- Lower 8 bits: Second original character.

We can reverse this using bitwise operations.

## Step 3: Decode the File

First, navigate to the directory containing the `enc` file.

Run the following Python script:

```bash
python3 << PY
with open("enc", "r", encoding="utf-8") as file:
    encoded = file.read()

flag = ""

for char in encoded:
    value = ord(char)

    first = value >> 8
    second = value & 0xFF

    flag += chr(first) + chr(second)

print(flag)
PY
```

### Explanation

**1. Read the encoded file**

```python
with open("enc", "r", encoding="utf-8") as file:
    encoded = file.read()
```

Read the file in text mode to recover the Unicode characters.

**2. Extract the original characters**

```python
first = value >> 8
second = value & 0xFF
```

- `>> 8` shifts the value right by 8 bits to extract the higher byte.
- `& 0xFF` masks the value to extract the lower byte.

**3. Reconstruct the flag**

```python
flag += chr(first) + chr(second)
```

Convert both extracted values back into characters and append them to the original string.

## Step 4: Alternative Solution Using UTF-16BE

The transformation can also be reversed using Python's built-in encoding functionality.

```python
with open("enc", "r", encoding="utf-8") as file:
    encoded = file.read()

flag = encoded.encode("utf-16-be").decode("ascii")

print(flag)
```

This works because UTF-16BE stores each character as two bytes in big-endian order.

## Flag

```text
academy{16_bits_inst34d_of_8_d48b2a59}
```

## Key Takeaways

- Understood Python's `ord()` and `chr()` functions.
- Learned how bitwise left shifting (`<<`) works.
- Practiced extracting bytes using bitwise AND (`&`).
- Understood Unicode character representation.
- Learned the relationship between UTF-16BE and byte packing.
- Practiced reversing a custom encoding algorithm.

**Conclusion:** This challenge demonstrates how two 8-bit ASCII characters can be combined into one 16-bit Unicode value. By reversing the operation, we can recover the original flag without using any external decoding tools.