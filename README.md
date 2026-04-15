# CAPTCHA Test Pages

Sample HTML pages with different CAPTCHA types for testing and integration development.

## Quick Start

```bash
# Start local server (required for hCaptcha, Cloudflare Turnstile)
python server.py

# Open in browser
# http://localhost:8000
```

Custom pages (Math, Image/Text, Slider) also work by opening `index.html` directly.

## Pages Included

### Google reCAPTCHA (using official test keys)

| Page | Type | Test Site Key |
|------|------|--------------|
| `recaptcha-v2-checkbox.html` | Checkbox ("I'm not a robot") | `6LeIxAcTAAAAAJcZVRqyHh71UMIEGNQ_MXjiZKhI` |
| `recaptcha-v2-invisible.html` | Invisible (no checkbox) | Same key |
| `recaptcha-v3.html` | Score-based (0.0–1.0) | Same key |

**Test Secret Key:** `6LeIxAcTAAAAAGG-vFI1TnRWxMZNFuojJ4WifJWe`

### Third-Party Providers

| Page | Provider | Test Site Key |
|------|----------|--------------|
| `hcaptcha.html` | hCaptcha | `10000000-ffff-ffff-ffff-000000000001` |
| `cloudflare-turnstile.html` | Cloudflare | `1x00000000000000000000AA` (pass), `2x00000000000000000000AB` (fail), `3x00000000000000000000FF` (interactive) |

### Custom / Self-Hosted (no API keys needed)

| Page | Description |
|------|-------------|
| `math-captcha.html` | Arithmetic challenges (add, subtract, multiply) |
| `image-text-captcha.html` | Distorted text on canvas (easy/medium/hard difficulty) |
| `slider-captcha.html` | Drag puzzle piece or slide-to-unlock |

## Project Structure

```
Captcha CloudFlare/
├── index.html                          # Dashboard with links to all pages
├── server.py                           # Python HTTP server
├── README.md
├── css/
│   └── styles.css                      # Shared styles
└── pages/
    ├── recaptcha-v2-checkbox.html       # reCAPTCHA v2 checkbox
    ├── recaptcha-v2-invisible.html      # reCAPTCHA v2 invisible
    ├── recaptcha-v3.html                # reCAPTCHA v3 score-based
    ├── hcaptcha.html                    # hCaptcha
    ├── cloudflare-turnstile.html        # Cloudflare Turnstile
    ├── math-captcha.html                # Custom math CAPTCHA
    ├── image-text-captcha.html          # Custom image/text CAPTCHA
    └── slider-captcha.html              # Custom slider CAPTCHA
```

## Test Keys Reference

All test keys are officially provided by each CAPTCHA provider for development and testing:

- **Google reCAPTCHA**: [FAQ - Automated Tests](https://developers.google.com/recaptcha/docs/faq)
- **hCaptcha**: [Integration Testing Keys](https://docs.hcaptcha.com/#integration-testing-test-keys)
- **Cloudflare Turnstile**: [Testing](https://developers.cloudflare.com/turnstile/troubleshooting/testing/)

## Requirements

- Python 3.x (for `server.py`)
- Modern web browser
- Internet connection (for Google reCAPTCHA, hCaptcha, and Cloudflare Turnstile JS files)
