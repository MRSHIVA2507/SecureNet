# SecureNet

SecureNet is a Flask-based website analysis tool that extracts useful metadata, SEO signals, security headers, social links, technology hints, and content metrics from a submitted website URL.

The current application entry point is `app3.py`, and the user interface is rendered through `templates/index3.html`.

## Features

- Website URL analysis from a simple web form.
- Automatic URL cleanup by adding `https://` when no protocol is provided.
- Basic identity extraction:
  - Page title
  - Meta description
  - Meta keywords
  - Meta author
  - Favicon
- SEO and Open Graph inspection:
  - Open Graph title
  - Open Graph description
  - Open Graph image
  - Robots meta tag
  - Viewport meta tag
  - Canonical URL
- Security header checks:
  - HTTPS usage
  - `X-Frame-Options`
  - `Strict-Transport-Security`
  - `Content-Security-Policy`
  - Server header
- Technology detection for common frontend and CMS signals:
  - WordPress
  - Bootstrap
  - Tailwind CSS
  - React
  - Vue.js
  - jQuery
  - Google Analytics
  - `X-Powered-By` header
- Social media link detection:
  - Facebook
  - X/Twitter
  - Instagram
  - LinkedIn
  - YouTube
  - GitHub
- Content and structure metrics:
  - Page load time
  - Page size
  - Word count
  - Heading counts
  - Internal and external link counts
  - Image count
  - Missing image alt text count
- In-memory usage statistics:
  - Total successful searches
  - Recent top searches
- Responsive glass-style web interface with external CDN assets for fonts, icons, and tilt animation.

## Project Structure

```text
SecureNet/
|-- app3.py
|-- templates/
|   `-- index3.html
|-- Phising-Website detection using ML.pdf
`-- README.md
```

## Requirements

- Python 3.8 or later
- Internet connection for analyzing websites
- Internet connection for loading UI assets from external CDNs

Python packages:

- `flask`
- `requests`
- `beautifulsoup4`

## Setup

1. Open a terminal in the project folder:

   ```bash
   cd SecureNet
   ```

2. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

3. Activate the virtual environment.

   On Windows:

   ```bash
   .venv\Scripts\activate
   ```

   On macOS or Linux:

   ```bash
   source .venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install flask requests beautifulsoup4
   ```

## Execution Guide

1. Start the Flask app:

   ```bash
   python app3.py
   ```

2. Open the local application in your browser:

   ```text
   http://127.0.0.1:5000
   ```

3. Enter a website URL, for example:

   ```text
   example.com
   ```

4. Click **Analyze** to view the extracted website details, SEO data, security headers, technology stack, social links, and content metrics.

## Notes

- The app runs with `debug=True`, which is suitable for development. Disable debug mode before deploying publicly.
- Search statistics are stored in memory, so they reset whenever the Flask server restarts.
- The analyzer depends on the target website allowing HTTP requests. Some websites may block automated requests or return limited content.
- This tool provides inspection results based on visible HTML and response headers. It should not be treated as a full security audit or malware/phishing verdict.
- The included PDF appears to be a reference document related to phishing website detection using machine learning.

## Troubleshooting

- If Flask is not found, make sure the virtual environment is active and dependencies are installed.
- If a website fails to analyze, verify that the URL is correct and accessible from your network.
- If the page opens but icons or fonts do not load, check your internet connection because the UI uses CDN-hosted assets.
- If port `5000` is already in use, run the app on another port by editing the final line in `app3.py`, for example:

  ```python
  app.run(debug=True, port=5001)
  ```

## Copyright

Copyright (c) 2026 Shiva. All rights reserved.
