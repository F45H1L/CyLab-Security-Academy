# 2warm

## Challenge Description

Convert the decimal number `42` (base 10) into binary (base 2).

## Solution

### Step 1: Understand the conversion

- Base 10 represents decimal numbers.
- Base 2 represents binary numbers (using only `0` and `1`).

We need to convert:

`42 (base 10) → Binary (base 2)`

### Step 2: Convert Decimal to Binary

Divide the decimal number by 2 repeatedly and record the remainders.

| Division | Quotient | Remainder |
| -------- | -------- | --------- |
| 42 ÷ 2   | 21       | 0         |
| 21 ÷ 2   | 10       | 1         |
| 10 ÷ 2   | 5        | 0         |
| 5 ÷ 2    | 2        | 1         |
| 2 ÷ 2    | 1        | 0         |
| 1 ÷ 2    | 0        | 1         |

Read the remainders from **bottom to top**.

Result: `101010`

### Step 3: Verify the Answer

Convert the binary number back to decimal using powers of 2.

```text
101010 (Binary)

= (1 × 2⁵) + (0 × 2⁴) + (1 × 2³)
  + (0 × 2²) + (1 × 2¹) + (0 × 2⁰)

= 32 + 0 + 8 + 0 + 2 + 0

= 42 (Decimal)
```

The conversion is correct.

## Flag

```text
academy{101010}
```

## Key Takeaway

- Decimal to Binary: Repeatedly divide by 2 and read the remainders from bottom to top.
- Binary to Decimal: Multiply each binary digit by its corresponding power of 2 and add the results.

**Concepts Learned:** Number Systems, Decimal-to-Binary Conversion, Binary Representation.