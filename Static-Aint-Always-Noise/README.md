# Static Ain't Always Noise

**Category:** General Skills  
**Difficulty:** Easy  
**Technique:** Static Binary Analysis – String Extraction

## Challenge Description

The challenge provides a binary file named `static` and a Bash script named `ltdis.sh`.

The objective is to inspect the binary and locate the hidden flag. The provided script helps extract readable strings from the binary, making it easier to identify interesting information without executing the file.

## Files Provided

- `static` – Binary file to analyze.
- `ltdis.sh` – Bash script used to extract strings and generate analysis files.

## Tools Used

- Linux
- Bash
- `ltdis.sh`
- `grep`
- `cat`

## Solution

### 1. Download the Challenge Files

Download both files from the challenge page and place them in the same directory.

### 2. Give Execute Permission to the Script

Before running the Bash script, grant it executable permission:

```bash
chmod +x ltdis.sh
```

### 3. Execute the Script

Run the script against the provided binary:

```bash
./ltdis.sh static
```

The script generates two output files:

- `static.ltdis.x86_64.txt` – Contains disassembly information.
- `static.ltdis.strings.txt` – Contains readable strings extracted from the binary.

### 4. Inspect the Extracted Strings

Since the challenge focuses on finding readable data embedded in the binary, inspect the strings output:

```bash
cat static.ltdis.strings.txt
```

To make the search easier, filter the output for potential flag-related keywords:

```bash
grep -Ei 'flag|academy|cylab' static.ltdis.strings.txt
```

### 5. Identify the Flag

Among the extracted strings, the following entry was found:

```text
3020 academy{d15a5m_t34s3r_d6dd7d0d}
```

The string `academy{...}` matches the expected CyLabAcademy flag format.

## Flag

```text
academy{d15a5m_t34s3r_d6dd7d0d}
```

## Key Findings

- The flag was embedded directly in the binary as initialized global data.
- The `ltdis.sh` script extracted readable strings from the executable.
- The disassembly output was not required to solve this challenge.
- The `3020` value indicates the offset where the extracted string was found.
- The presence of the string `flag` in the output provided an additional clue.

## What I Learned

1. How to perform basic static analysis of a binary file.
2. How to use a Bash script to extract readable strings.
3. How to filter large outputs using `grep`.
4. Why inspecting embedded strings can be an effective first step when analyzing unknown binaries.
5. Not every binary challenge requires disassembly or reverse engineering. Sometimes, the required information is already stored as readable data.

## Conclusion

This challenge demonstrated that useful information, including flags, can be embedded directly inside executable files. By using the provided script and inspecting the extracted strings, I was able to locate the flag without executing or disassembling the binary.