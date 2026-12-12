
# Information

**Platform:** CYLAB Academy  
**Category:** Forensics  
**Difficulty:** Easy

## Challenge Description

Files can always be changed in a secret way. Can you find the flag?

**Provided File:** `cat.jpg`

## Tools Used

- ExifTool
- Base64

## Solution

### Step 1: Download the Challenge File

Download `cat.jpg` from the challenge page and navigate to the directory containing the file.

### Step 2: Inspect Image Metadata

Use ExifTool to examine the metadata embedded in the JPEG file.

```bash
exiftool cat.jpg
```

Among the metadata fields, the `License` field contains a suspicious Base64-encoded string.

```text
License: YWNhZGVteXt0aGVfbTN0YWRhdGFfMXNfbW9kaWZpZWR9
```

### Step 3: Decode the Base64 String

Copy the encoded value and decode it using the following command:

```bash
echo 'YWNhZGVteXt0aGVfbTN0YWRhdGFfMXNfbW9kaWZpZWR9' | base64 -d
```

### Step 4: Retrieve the Flag

The decoded output reveals the flag:

```text
academy{the_m3tadata_1s_modified}
```

## Flag

`academy{the_m3tadata_1s_modified}`

## Key Takeaways

- Use ExifTool to inspect image metadata.
- Metadata fields such as `License`, `Comment`, and `Description` may contain hidden information.
- Base64 is an encoding technique that can be used to conceal readable text.
- Always inspect file metadata during digital forensic investigations.