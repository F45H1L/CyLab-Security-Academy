# Tab, Tab, Attack

**Category:** General Skills  
**Difficulty:** Easy  
**Platform:** CyLab Academy

## Objective

Navigate through a deeply nested directory structure using Linux Terminal Tab Autocompletion and retrieve the flag from a compiled executable.

## Approach

### 1. Extract the ZIP file

Downloaded and extracted `Addadshashanammu.zip` using:

```bash
unzip Addadshashanammu.zip
```

### 2. Navigate using Tab Autocompletion

Entered the extracted directory and used Linux Tab Autocompletion to navigate through the nested directory structure.

The directory chain contained seven levels. Each directory had exactly one entry, allowing Tab to complete the directory names without ambiguity.

### 3. Identify the executable

Reached the deepest directory:

```text
Assurnabitashpi/Maelkashishi/Onnissiralis/Ularradallaku
```

Listed the directory contents:

```bash
ls -la
```

Found two files:

- `fang-of-haynekhtnamet` – Compiled executable.
- `fang-of-haynekhtnamet.c` – C source file.

### 4. Extract the flag

Used the `strings` command to inspect readable strings inside the compiled executable and filtered the output for the flag format.

```bash
strings fang-of-haynekhtnamet | grep -i "academy{"
```

The command returned:

```text
*ZAP!* academy{l3v3l_up!_t4k3_4_r35t!_adcce559}
```

## Flag

```text
academy{l3v3l_up!_t4k3_4_r35t!_adcce559}
```

## Key Learnings

- Linux Terminal Tab Autocompletion.
- Navigating deeply nested directory structures.
- Understanding unique command-line completions.
- Using `ls` to inspect directory contents.
- Using `strings` to extract readable text from compiled binaries.
- Using `grep` to filter command output.

**Status:** Successfully Completed