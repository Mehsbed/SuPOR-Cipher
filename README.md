# SuPOR Cipher Suite

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![customtkinter](https://img.shields.io/badge/customtkinter-5.2+-00ff41?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)

> Lightweight SuPOR stream cipher desktop app for encrypting/decrypting files with a hacker/glass UI.

## 🛰 Overview

SuPOR Cipher Suite is a Python desktop application that implements the SuPOR stream cipher over arbitrary byte data (text, images, PDFs, DOCX, etc.). It adapts the single-round SuPOR design—Substitution, Permutation, XOR, Right Circular Shift, and Swap—to file bytes and pairs it with a dark glassmorphic customtkinter interface.

## ✨ Features

- **Cross-file encryption**: Works with any file type (raw bytes).
- **One-time 64-bit key**: Generated per encryption and saved as `.key`.
- **Reversible pipeline**: Proper inverse steps for decryption.
- **Glassmorphism UI**: Dark mode, neon green accents, toast notifications.
- **Animations**: Smooth fade-in when switching views.
- **Error handling**: Friendly dialogs for missing/invalid selections.

## 🛠 Technical Stack

- **Language**: Python 3.12+
- **GUI**: customtkinter, tkinter file dialogs
- **Array ops**: numpy
- **Crypto primitives**: secrets for 64-bit key generation, AES S-box tables
- **Image support**: pillow (UI compatibility)

## 🚀 Getting Started

### Prerequisites

- Python 3.12+ installed
- pip available on PATH

### Installation

```bash
pip install --upgrade pip
pip install customtkinter pillow numpy
```

### Run

```bash
python main.py
```

The window opens with **Encrypt** and **Decrypt** options.

## 🧭 Usage

1. **Encrypt**
   - Click **Encrypt File** → **Select File** (e.g., `.txt`, `.png`, `.jpg`, `.pdf`, `.docx`).
   - Click **Encrypt & Save** → choose destination. Generates `<name>.supor` and `<name>.supor.key` (hex key).
2. **Decrypt**
   - Click **Decrypt File** → pick the `.supor` file.
   - Click **Select Key File** → pick the matching `.key`.
   - Click **Decrypt & Save** → choose output path for restored file.

Keep the `.key` file safe—decryption requires the exact key.

## 📦 Project Structure

```
.
├── cipher_engine.py   # SuPORCipher core (encrypt/decrypt bytes)
├── gui.py             # customtkinter glass UI
└── main.py            # entry point
```

## 🔐 SuPOR Flow (bytes)

Encryption: Substitution → Permutation (seeded by 64-bit key) → XOR with key → Right circular shift (9) → Adjacent swap.  
Decryption: Swap → Left shift → XOR → Inverse permutation → Inverse S-box.

## 🧪 Testing Quick Check

```bash
python - <<'PY'
from cipher_engine import SuPORCipher
data = b"suPOR-test"
c = SuPORCipher()
ct, key = c.encrypt_bytes(data)
pt = c.decrypt_bytes(ct, key)
assert pt == data
print("ok", key)
PY
```

## 🤝 Contributing

1. Fork the repo
2. Create a branch (`git checkout -b feature/amazing-feature`)
3. Commit (`git commit -m "Add amazing feature"`)
4. Push and open a PR

## 📝 License

MIT License. See `LICENSE` if present.

## 📞 Contact

- Project Link: https://github.com/Mehsbed/SuPOR-Cipher
- Email: (add your contact)

## 📊 Roadmap

- [ ] Persist app settings (theme toggles, recent paths)
- [ ] Drag-and-drop file support
- [ ] Progress bar for large files
- [ ] Basic integrity tag (e.g., HMAC) option
- [ ] Packaged binaries (PyInstaller)

---

Inspired by the structured README style used in [Ligamentro](https://github.com/Mehsbed/ligamentro/blob/main/README.md).

