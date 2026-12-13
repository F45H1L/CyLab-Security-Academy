# Wave a Flag

**Platform:** CyLab Academy  
**Category:** General Skills  
**Difficulty:** Easy

## Objective

The objective of this challenge is to interact with a command-line binary and discover its hidden information by invoking its built-in help functionality.

## Tools Used

- Kali Linux
- Linux Terminal
- `wget`
- `chmod`

## Step-by-Step Walkthrough

### 1. Download the Binary

Download the challenge binary using `wget`.

```bash
wget https://challenge-files.cylabacademy.net/library/66dd9288cd84ecc152a833ed9b86decbf99f8f652f2989fa5bd37801de613ed6/warm
```

### 2. Grant Execution Permissions

By default, the downloaded binary may not have execution permissions.

Use `chmod` to make it executable.

```bash
chmod +x warm
```

### 3. Execute the Binary Without Arguments

Run the program without providing any arguments.

```bash
./warm
```

Observe the output carefully. The program provides a message indicating what it expects from the user.

### 4. Invoke the Help Flag

Most command-line programs support common help arguments such as `-h` and `--help`.

Try the following:

```bash
./warm -h
```

If necessary, try:

```bash
./warm --help
```

The program processes the supplied argument and displays its helpful information.

### 5. Retrieve the Flag

Examine the output returned by the program and identify the challenge flag.

## Technical Concepts Learned

### Command-Line Arguments

Command-line arguments allow users to pass information directly to a program when executing it.

In C, command-line arguments are commonly handled using:

```c
int main(int argc, char *argv[])
```

- `argc`: Number of command-line arguments.
- `argv[0]`: Name or path of the executable.
- `argv[1]`: First argument supplied by the user.

### Common Help Flags

| Argument | Purpose |
|---|---|
| `-h` | Displays help information |
| `--help` | Displays detailed usage information |

**Important:** Help flags are conventions, not universal standards. Not every program supports them.

## Key Takeaways

- Learned how to download and execute a Linux binary.
- Understood how to provide command-line arguments.
- Explored common help flags used by command-line tools.
- Learned the basics of `argc` and `argv` in C.
- Understood that a program's initial output can provide clues about how to interact with it.

## Conclusion

This challenge demonstrates that sometimes the simplest approach is to read the program's output carefully and understand what it expects.

Instead of immediately using advanced tools, start with basic command-line interaction and explore the available options.

## Flag

```
academy{b1scu1ts_4nd_gr4vy_f0ec5a4}
```