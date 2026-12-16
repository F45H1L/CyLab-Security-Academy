# GET aHEAD

## Challenge Information

| Field      | Details                                                                                |
| ---------- | -------------------------------------------------------------------------------------- |
| Platform   | CyLab Academy                                                                          |
| Challenge  | GET aHEAD                                                                              |
| Category   | Web Exploitation                                                                       |
| Difficulty | Easy                                                                                   |
| Target URL | [http://chatelaine.cylabacademy.net:25477/](http://chatelaine.cylabacademy.net:25477/) |
| Tool Used  | cURL                                                                                   |

## Objective

Find the hidden flag stored on the challenge server.

## Initial Analysis

The challenge webpage provides two buttons:

- GET – Sends an HTTP GET request.
- POST – Sends an HTTP POST request.

The challenge hints suggest that the server may handle another HTTP request method differently.

HTTP supports several request methods, including GET, POST, HEAD, OPTIONS, PUT, and DELETE.

Based on the hints, I decided to investigate the **HEAD** method.

## Exploitation

### Step 1: Send a HEAD Request

I opened my Kali Linux terminal and executed the following command:

```bash
curl -I http://chatelaine.cylabacademy.net:25477/
```

**Explanation:**

- `curl` – Command-line tool used to make HTTP requests.
- `-I` – Sends an HTTP HEAD request and displays the response headers.

### Step 2: Analyze the Response

The server returned the following response:

```http
HTTP/1.1 200 OK
Date: Wed, 16 Dec 2026 16:55:35 GMT
Server: Apache/2.4.38 (Debian)
X-Powered-By: PHP/7.2.34
flag: academy{r3j3ct_th3_du4l1ty_e00b94b}
Content-Type: text/html; charset=UTF-8
```

Upon inspecting the HTTP response headers, I discovered a custom header named `flag`.

The server exposed the flag directly in this response header.

## Flag

```text
academy{r3j3ct_th3_du4l1ty_e00b94b}
```

## Conclusion

The challenge demonstrated how different HTTP request methods can produce different server responses.

By using the HEAD method instead of GET or POST, I was able to retrieve the response headers and discover the hidden flag.

### Key Learnings

- Understanding HTTP request methods.
- Using cURL to send custom HTTP requests.
- Inspecting HTTP response headers.
- Identifying information disclosure through custom response headers.

**Challenge Status:** Solved