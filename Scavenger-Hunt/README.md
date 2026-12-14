# Scavenger Hunt

**Category:** Web Exploitation
**Difficulty:** Easy
**Platform:** CyLab Academy
**Challenge:** Scavenger Hunt

## Objective

Find the hidden information scattered across the website by inspecting its source code, loaded resources, and hidden files. Collect all five flag fragments and combine them to obtain the final flag.

## Methodology

### 1. Inspect the HTML Source Code

Opened the challenge website and viewed its page source using:

- Browser shortcut: `Ctrl + U`

Identified the following resources loaded by the landing page:

- `mycss.css`
- `myjs.js`

While inspecting the HTML source, discovered the first flag fragment inside an HTML comment:

```html
<!-- Here's the first part of the flag: academy{t -->
```

**Part 1:** `academy{t`

### 2. Inspect the CSS File

Opened `mycss.css` directly in the browser and inspected its contents.

Found a comment containing the second flag fragment:

```css
/* CSS makes the page look nice, and yes, it also has part of the flag. Here's part 2: h4ts_4_l0 */
```

**Part 2:** `h4ts_4_l0`

### 3. Inspect the JavaScript File

Opened `myjs.js` and inspected the comments.

Found the third flag fragment along with a clue pointing towards an Apache configuration file.

```javascript
# Part 3: t_0f_pl4c
# I think this is an apache server... can you Access the next flag?
```

**Part 3:** `t_0f_pl4c`

### 4. Access the .htaccess File

The JavaScript comment hinted at an Apache configuration file.

Identified `.htaccess` as the target and accessed it directly:

```text
http://xebec.cylabacademy.net:21751/.htaccess
```

The file contained the fourth flag fragment and another clue pointing towards a macOS-generated file.

```text
# Part 4: 3s_2_lO0k
# I love making websites on my Mac, I can Store a lot of information there.
```

**Part 4:** `3s_2_lO0k`

### 5. Access the .DS_Store File

The final clue referred to `.DS_Store`, a hidden metadata file automatically created by macOS to store folder display information.

Accessed it directly:

```text
http://xebec.cylabacademy.net:21751/.DS_Store
```

The file contained the final flag fragment:

```text
Congrats! You've completed the scavenger hunt! Part 5: _dbfd80a}
```

**Part 5:** `_dbfd80a}`

## Flag Collection

| Source      | Flag Fragment |
| ----------- | ------------- |
| HTML Source | `academy{t`   |
| mycss.css   | `h4ts_4_l0`   |
| myjs.js     | `t_0f_pl4c`   |
| .htaccess   | `3s_2_lO0k`   |
| .DS_Store   | `_dbfd80a}`   |

## Final Flag

```text
academy{th4ts_4_l0t_0f_pl4c3s_2_lO0k_dbfd80a}
```

## Key Takeaways

- HTML comments can expose sensitive information.
- CSS and JavaScript files should be included during web reconnaissance.
- Publicly accessible configuration files can reveal information.
- Hidden files such as `.htaccess` and `.DS_Store` may expose sensitive data.
- Following clues and identifying filename patterns can help discover hidden resources.

## Security Recommendations

- Avoid storing sensitive information in HTML comments or client-side resources.
- Restrict public access to configuration and metadata files.
- Disable unnecessary directory and file exposure.
- Review publicly accessible files before deploying a website.
- Include hidden-file checks in web security assessments.

## Conclusion

Successfully completed the Scavenger Hunt by inspecting the HTML source, CSS, JavaScript, and hidden server files.

The challenge demonstrated the importance of information gathering and file enumeration during web application security assessments.