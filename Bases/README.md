
# Bases

**Category:** General Skills  
**Difficulty:** Easy

## Challenge

What does this string mean?

```text
bDNhcm5fdGgzX3IwcDM1
```

The hint suggests that it has something to do with bases.

## Solution

The given string is encoded using **Base64**.

To decode it, use the Linux `base64` command:

```bash
echo "bDNhcm5fdGgzX3IwcDM1" | base64 -d
```

### Decoded Output

```text
l3arn_th3_r0p35
```

The decoded text uses leetspeak:
- `3` represents `e`
- `0` represents `o`

The intended phrase is:

```text
learn_the_ropes
```

## Flag

```text
academy{l3arn_th3_r0p35}
```

## Key Takeaways

- Base64 is an encoding scheme used to represent binary data as ASCII text.
- Recognizing common encoding patterns is useful in CTF challenges.
- Linux provides the `base64 -d` command for decoding Base64 strings.