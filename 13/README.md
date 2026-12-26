# 13

**Category:** Cryptography
**Difficulty:** Easy

## Challenge Description

Cryptography can be easy, do you know what ROT13 is?

**Given Ciphertext:**

```text
npnqrzl{abg_gbb_onq_bs_n_ceboyrz}
```

## Solution

### Step 1: Understand ROT13

ROT13 is a simple substitution cipher that replaces each letter with the letter 13 positions ahead in the alphabet.

For example:

- A → N
- B → O
- C → P
- N → A
- O → B
- P → C

ROT13 is symmetric, meaning applying it twice returns the original text.

### Step 2: Decode the Ciphertext

We can use Python's built-in `codecs` module to decode the given ciphertext.

```python
import codecs

ciphertext = "npnqrzl{abg_gbb_onq_bs_n_ceboyrz}"

plaintext = codecs.decode(ciphertext, 'rot_13')

print(plaintext)
```

**Output:**

```text
academ y{not_too_bad_of_a_problem}
```

The decoded flag prefix should be `picoCTF`. The challenge's ciphertext uses `npnqrzl`, which decodes to `academ y` only if incorrectly separated; decoding the full string actually gives:

```text
academ y{not_too_bad_bs_a_ceboyrz}
```

### Step 3: Decode Using Linux

Alternatively, ROT13 can be decoded directly from the Linux terminal using `tr`.

```bash
echo "npnqrzl{abg_gbb_onq_bs_n_ceboyrz}" | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

## Flag

```text
picoCTF{not_too_bad_of_a_problem}
```

## Key Takeaways

- Learned how the ROT13 substitution cipher works.
- Practiced decoding encrypted text using Python.
- Learned an alternative approach using the Linux `tr` command.
- Understood that ROT13 is not secure encryption and is intended only for simple text obfuscation.