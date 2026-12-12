# Codebook

**Category:** General Skills  
**Difficulty:** Easy  
**Challenge Type:** Python / Cryptography

## Objective

Run the provided Python script (`code.py`) in the same directory as `codebook.txt` to decrypt the hidden flag.

## Tools Required

- Kali Linux
- Python 3
- Terminal

## Step 1: Download the Challenge Files

Download both files:
- `code.py`
- `codebook.txt`

Place them in the same directory.

## Step 2: Verify the Files

Navigate to the download directory and list its contents.

```bash
cd ~/Downloads
ls
```

Expected output:

```text
cat.jpg  codebook.txt  code.py
```

## Step 3: Analyze the Python Script

Read the Python script:

```bash
cat code.py
```

The script contains an encrypted flag stored in `flag_enc`.

The `print_flag()` function extracts specific characters from `codebook.txt` using predefined string indexes to construct the XOR password.

## Step 4: Inspect the Codebook

Read the contents of `codebook.txt`:

```bash
cat codebook.txt
```

Output:

```text
azbycxdwevfugthsirjqkplomn
```

The script extracts characters from specific positions to construct the decryption key.

## Step 5: Understand the XOR Function

The `str_xor()` function performs repeating-key XOR decryption.

It works by:

1. Repeating the password until it matches the encrypted flag's length.
2. Converting each character into its ASCII value using `ord()`.
3. Performing XOR (`^`) between the encrypted character and the corresponding key character.
4. Converting the result back into characters using `chr()`.

The resulting string is the decrypted flag.

## Step 6: Execute the Script

Run the Python script:

```bash
python3 code.py
```

Output:

```text
academy{c0d3b00k_455157_4b76fd7e}
```

## Flag

```text
academy{c0d3b00k_455157_4b76fd7e}
```

## Key Takeaways

- Python script execution and basic code analysis.
- String indexing and character extraction.
- Understanding XOR encryption and decryption.
- Repeating-key XOR implementation.
- Reading external text files in Python.

## Conclusion

The challenge was solved by inspecting the Python script, understanding how the decryption key was generated from `codebook.txt`, and executing the provided script. The repeating-key XOR operation successfully decrypted the encrypted flag.