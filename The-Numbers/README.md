# The Numbers – picoCTF 2019

**Category:** Cryptography  
**Difficulty:** Easy  
**Author:** Danny  
**Platform:** picoCTF 2019

## Challenge Description

The challenge provides an image containing a sequence of numbers and asks:

> The numbers... what do they mean?

The objective is to decode the hidden message and recover the flag.

## Solution

### Step 1: Analyze the challenge

The challenge provides an image containing numbers. The hints suggest that:

- Each number represents a single character.
- The flag format is `picoCTF{}`.
- The numbers are relatively small and fall within a range that suggests an alphabet-based substitution.

### Step 2: Identify the cipher

The challenge uses the **A1Z26 cipher**.

In this substitution cipher, each number represents the corresponding position of a letter in the English alphabet.

| Number | Letter |
|---|---|
| 1 | A |
| 2 | B |
| 3 | C |
| 4 | D |
| ... | ... |
| 26 | Z |

For example:

- 16 = P
- 9 = I
- 3 = C
- 15 = O
- 20 = T
- 6 = F

The decoded sequence begins with `PICOCTF`, confirming that the cipher identification is correct.

### Step 3: Decode the message

Using the same A1Z26 mapping, convert the remaining numbers into their corresponding alphabetic characters.

Read the numbers in normal reading order, preserving the sequence.

The decoded message is:

```text
THENUMBERSMASON
```

### Step 4: Recover the flag

Combine the decoded message with the expected picoCTF flag format.

**Final Flag:**

```text
picoCTF{THENUMBERSMASON}
```

## Key Takeaways

- Learned to identify the A1Z26 substitution cipher.
- Understood how alphabet positions can represent letters.
- Used the known flag format to validate the decoded message.
- Practiced basic cryptographic analysis without requiring external tools or scripts.

## Tools Used

- Manual decoding
- Alphabet position reference (A1Z26)

**Challenge Status:** Solved ✅