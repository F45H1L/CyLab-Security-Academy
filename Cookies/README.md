# Cookies

**Platform:** CyLabAcademy
**Category:** Web Exploitation
**Difficulty:** Easy
**Target:** [http://chatelaine.cylabacademy.net:19733/](http://chatelaine.cylabacademy.net:19733/)

## Objective

Investigate how the website uses cookies and identify whether manipulating cookie values can reveal hidden information and retrieve the flag.

## Methodology

### 1. Access the Website

Opened the challenge URL in the browser and inspected the web application's behavior.

### 2. Inspect Browser Cookies

1. Opened Developer Tools using `F12`.
2. Navigated to the **Application** tab in Chrome.
3. Selected **Storage → Cookies**.
4. Selected the challenge website.
5. Inspected the available cookies and identified a cookie named `name`.

### 3. Cookie Manipulation

The `name` cookie contained a numeric value.

Modified the cookie value and refreshed the webpage to observe changes in the application's response.

By testing different numeric values, I discovered that the application used the cookie value to determine which cookie entry to display.

### 4. Retrieve the Flag

Continued testing different cookie values until the application returned the flag.

**Flag:**

```text
academy{3v3ry1_l0v3s_c00k135_90a3a7cb}
```

## Vulnerability Identified

**Client-Side Cookie Manipulation**

The application relied on a user-controlled cookie value to determine the displayed content.

Insufficient server-side validation allowed users to modify the cookie and access different entries.

## Key Takeaways

- Learned how to inspect cookies using browser Developer Tools.
- Practiced modifying HTTP cookie values.
- Understood the security risks of trusting client-controlled input.
- Learned the importance of server-side validation and authorization.

## Mitigation

- Never trust client-controlled cookie values.
- Validate and sanitize cookie data on the server.
- Implement proper authorization checks.
- Use signed or authenticated cookies when appropriate.
- Avoid exposing sensitive information through predictable identifiers.

## Status

**Completed – Flag Successfully Retrieved.**