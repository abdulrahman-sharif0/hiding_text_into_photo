[README.md](https://github.com/user-attachments/files/36682693/README.md)
# AES-256 Image Steganography

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Encryption](https://img.shields.io/badge/Encryption-AES--256--CBC-2E7D32)
![Steganography](https://img.shields.io/badge/Steganography-LSB%20(PNG)-1565C0)

A simple Python tool that protects secret text messages by combining **AES-256-CBC encryption** with **LSB (Least Significant Bit) image steganography**. Your message is first encrypted with a password, converted to hexadecimal, and then hidden inside a PNG image—so it looks like a normal image while staying protected by your password.

---

## How It Works

**Encode (Hide a Message):**
```text
Plain Text + Password
        │
        ▼  AES-256-CBC (SHA-256 key derivation + IV + padding)
   Encrypted Data (Hex)
        │
        ▼  LSB Steganography
    Output PNG Image
```

**Decode (Read a Message):**
```text
Stego PNG Image
        │
        ▼  LSB Extraction
   Encrypted Data (Hex)
        │
        ▼  AES-256-CBC Decryption (same password)
   Original Plain Text
```

---

## Project Files

Keep all four files in the **same folder** with their **exact original filenames**:

```text
.
├── person4_app.py           # Main entry point (Interactive Menu & CLI)
├── ASE_abdulrahman (1).py   # AES-256-CBC encryption & decryption (SHA-256, IV, padding)
├── lsb_hide_function.py     # Hides hex-encoded encrypted data inside a PNG image
├── LSP_Hide.py              # Extracts hidden data from a stego PNG image
└── README.md
```

> **Important:** Do **not** rename any of the `.py` files (including the space and `(1)` in `ASE_abdulrahman (1).py`). `person4_app.py` loads the other three scripts dynamically using `importlib` by their exact filenames.

---

## Requirements & Setup

1. Make sure **Python 3** is installed.
2. Download all four `.py` files into the same folder.
3. Install the required libraries:

```bash
pip install pycryptodome pillow
```

---

## Usage

You can run the tool either through an **interactive menu** or directly from the **command line**.

### Option 1: Interactive Menu

```bash
python person4_app.py
```

Follow the on-screen menu to encrypt/hide a message or extract/decrypt one.

### Option 2: Command-Line (CLI)

**Encrypt and hide a message:**

```bash
python person4_app.py encode -t "Your secret message" -p "YourPassword" -i input.png -o stego.png
```

**Extract and decrypt a message:**

```bash
python person4_app.py decode -i stego.png -p "YourPassword"
```

### CLI Options

| Flag | Description | Used In |
| :--- | :--- | :--- |
| `-t` | Secret text message to encrypt and hide | `encode` |
| `-p` | Password used for AES-256 encryption / decryption | `encode`, `decode` |
| `-i` | Input PNG image path (cover image or stego image) | `encode`, `decode` |
| `-o` | Output stego PNG image path | `encode` |

---

## Notes & Tips

* **Use PNG images:** Save and share the output image as `.png` without compressing it (lossy formats like JPEG or messaging-app compression will damage the hidden bits).
* **Remember your password:** The exact same password used during `encode` is required for `decode`.
* **Built-in orchestration:** No edits to the individual modules are needed—just run `person4_app.py` and it connects the encryption, hiding, and extraction scripts automatically.
