# Magikarp Ground Mission

**Category:** General Skills  
**Difficulty:** Easy  
**Platform:** CyLab Academy

## Objective

Connect to the challenge machine through SSH, navigate between Linux directories, inspect files, and recover three flag fragments to reconstruct the complete flag.

## 1. Establish SSH Connection

Connected to the challenge machine using the provided credentials.

```bash
ssh ctf-player@chatelaine.cylabacademy.net -p 35353
```

**Password:** `f6904eaa`

## 2. Locate the First Flag Fragment

After successfully connecting, listed the files in the current directory.

```bash
ls
```

**Output:**
```text
1of3.flag.txt
instructions-to-2of3.txt
```

Read both files to identify the first fragment and the next navigation instruction.

```bash
cat *
```

**Findings:**

- First flag fragment: `academy{xxsh_`
- Navigation instruction: `Next, go to the root of all things, more succinctly /`

## 3. Locate the Second Flag Fragment

The instruction indicated that the next fragment was located in the root directory (`/`).

Navigated to the root directory and listed its contents.

```bash
cd /
ls
```

**Output:**
```text
2of3.flag.txt
instructions-to-3of3.txt
```

Read the second fragment.

```bash
cat 2of3.flag.txt
```

**Finding:**

```text
0ut_0f_//4t3r_
```

Then inspected the next instruction.

```bash
cat instructions-to-3of3.txt
```

**Instruction:** `Lastly, ctf-player, go home... more succinctly ~`

## 4. Locate the Third Flag Fragment

The `~` symbol represents the current user's home directory.

Navigated to the home directory and verified the current location.

```bash
cd ~
pwd
```

**Output:**
```text
/home/ctf-player
```

Listed all files, including hidden files.

```bash
ls -la
```

Located the third fragment:

```text
3of3.flag.txt
```

Read its contents.

```bash
cat 3of3.flag.txt
```

**Finding:**

```text
47c47679}
```

## 5. Reconstruct the Final Flag

Combined all three fragments in their correct order.

| Fragment | Value |
|---|---|
| 1of3 | `academy{xxsh_` |
| 2of3 | `0ut_0f_//4t3r_` |
| 3of3 | `47c47679}` |

**Final Flag:**

```text
academy{xxsh_0ut_0f_//4t3r_47c47679}
```

## 6. Commands Learned

| Command | Purpose |
|---|---|
| `ssh` | Connect to a remote machine securely |
| `ls` | List directory contents |
| `ls -la` | List all files, including hidden files, with details |
| `cat` | Display file contents |
| `cd /` | Navigate to the root directory |
| `cd ~` | Navigate to the current user's home directory |
| `pwd` | Display the current working directory |

## 7. Key Learnings

- Understood Linux directory structure and navigation.
- Learned the difference between the root directory (`/`) and the home directory (`~`).
- Practiced reading files using `cat`.
- Used directory listings to locate hidden and regular files.
- Followed file-based instructions to recover multiple flag fragments.

## Conclusion

Successfully completed the Magikarp Ground Mission challenge by establishing an SSH connection, navigating through the Linux filesystem, following directory-based instructions, and combining three flag fragments to recover the final flag.