# 🔐 Password Generator CLI

A secure, customizable command-line tool for generating strong passwords. 
It includes a password strength analyzer and automatic clipboard copying.

![Python](https://img.shields.io/badge/Python-3.6%2B-blue) ![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- **Customizable:** Set length, exclude numbers, or exclude symbols.
- **Strength Analysis:** Instant visual feedback on password security (Weak/Medium/Strong).
- **Clipboard Support:** Automatically copies the new password to your clipboard.
- **Secure:** Uses Python's `random` module (or `secrets` can be swapped in) for character selection.

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/password-gen-cli.git
   cd password-gen-cli
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

**Generate a standard 12-character password:**
```bash
python gen.py
```

**Generate a long 20-character password and copy it:**
```bash
python gen.py -l 20 -c
```

**Generate a letters-only password (easier to remember):**
```bash
python gen.py -n -s
```

## ⚙️ Options

| Flag | Description |
|------|-------------|
| `-l` or `--length` | Set password length (default: 12). |
| `-n` or `--no-numbers` | Exclude numbers from the password. |
| `-s` or `--no-symbols` | Exclude symbols/punctuation. |
| `-c` or `--copy` | Automatically copy result to clipboard. |

## 📜 License

This project is licensed under the MIT License.