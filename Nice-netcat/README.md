# Nice netcat...

**Platform:** CyLab Academy  
**Category:** General Skills  
**Difficulty:** Easy  
**Tools Used:** Netcat (`nc`), Python 3  
**Topics:** ASCII Encoding, Decimal-to-Text Conversion

## Objective

Connect to a remote service using Netcat, inspect the numerical response, identify the encoding format, and convert the decimal ASCII values into readable text to retrieve the flag.

## Step 1: Establish a Connection

Started by connecting to the challenge server using Netcat.

```bash
nc xebec.cylabacademy.net 30712
```

The server returned a sequence of numbers, with each number appearing on a separate line.

```text
97
99
97
100
101
109
121
123
103
48
48
100
95
107
49
116
116
121
33
95
110
49
99
51
95
107
49
116
116
121
33
95
102
54
55
51
57
125
10
```

## Step 2: Identify the Encoding

After inspecting the output, I noticed that the response consisted entirely of decimal numbers.

Based on the challenge hints, I identified that these numbers represented **ASCII character codes in base ten**.

ASCII (American Standard Code for Information Interchange) assigns numerical values to characters.

A few examples:

| Decimal | Character |
|---|---|
| 65 | A |
| 97 | a |
| 48 | 0 |
| 95 | _ |
| 123 | { |
| 125 | } |
| 10 | Newline |

## Step 3: Decode the ASCII Values

Used Python 3 to convert the decimal ASCII values into readable characters.

```python
numbers = """97 99 97 100 101 109 121 123 103 48 48 100 95
107 49 116 116 121 33 95 110 49 99 51 95 107
49 116 116 121 33 95 102 54 55 51 57 125 10"""

decoded = ''.join(chr(int(n)) for n in numbers.split())

print(decoded)
```

**Output:**

```text
academy{g00d_k1tty!_n1c3_k1tty!_f6739}
```

## Step 4: Understand the Python Functions

- `split()` – Separates the space-delimited decimal values.
- `int()` – Converts each decimal string into an integer.
- `chr()` – Converts an ASCII integer into its corresponding character.
- `join()` – Combines all decoded characters into a single string.

The final value `10` represents a newline character (`\n`), so it is not part of the flag.

## Flag

```text
academy{g00d_k1tty!_n1c3_k1tty!_f6739}
```

## Key Takeaways

- Learned how to establish a connection to a remote service using Netcat.
- Identified decimal ASCII encoding by inspecting the server response.
- Practiced converting decimal ASCII values into readable text.
- Used Python's `int()` and `chr()` functions for character conversion.
- Understood the difference between ASCII encoding and encryption.

**Conclusion:** Successfully retrieved the flag by identifying and decoding decimal ASCII values without requiring any encryption or complex decoding tools.