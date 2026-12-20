# First Grep

**Category:** General Skills  
**Difficulty:** Easy  
**Challenge:** First Grep

## Objective

Find the hidden flag inside a provided file without manually searching through its contents.

## Steps to Solve

### 1. Download the Challenge File

Download the file provided in the challenge and save it in the `Downloads` directory.

### 2. Navigate to the Download Directory

Open the Kali Linux terminal and navigate to the directory containing the downloaded file.

```bash
cd ~/Downloads
```

### 3. Search for the Flag Using grep

Instead of reading the entire file manually, use the Linux `grep` command to search for the keyword `academy`.

```bash
grep "academy" file
```

**Command breakdown:**
- `grep` – Searches for matching text patterns in a file.
- `"academy"` – The keyword being searched.
- `file` – The name of the file being searched.

### 4. Retrieve the Flag

The command returned the following output:

```text
academy{grep_is_good_to_find_things_6aa081cc}
```

## Flag

```text
academy{grep_is_good_to_find_things_6aa081cc}
```

## What I Learned

- Learned how to use the Linux `grep` command.
- Understood how to search for specific keywords in files.
- Learned that command-line text searching is much faster than manually inspecting large files.
- Recognized the usefulness of `grep` in cybersecurity investigations, especially when searching through log files for suspicious entries and indicators.

## Key Takeaway

The `grep` command is a useful Linux utility for efficiently searching text files. It is particularly valuable for SOC analysts when investigating logs, identifying suspicious patterns, and searching for specific indicators of compromise (IOCs).