# 🔐 Secure Message Encryptor

A lightweight desktop application built with **Python** and **Tkinter** that lets users encrypt and decrypt messages through a clean graphical interface — secured behind a secret key.

---

## 📌 Overview

**Secure Message Encryptor** demonstrates the basics of message encoding and decoding using **Base64** techniques. It provides a password-protected GUI where users can type any message, encrypt it into an unreadable format, and decrypt it back using the correct secret key.

This project is ideal for understanding the fundamentals of encoding, GUI development in Python, and basic access control logic.

---

## ✨ Features

- 🖥️ **Simple GUI** — built with Python's built-in Tkinter library
- 🔒 **Password Protection** — encryption and decryption require a secret key
- 🔡 **Message Encryption** — converts plain text to Base64-encoded ciphertext
- 🔓 **Message Decryption** — converts Base64-encoded text back to readable form
- 🔄 **Reset Button** — clears the input and key fields instantly
- 📋 **Inline Output** — results are displayed in a new popup window
- ⚡ **Lightweight** — no external dependencies; runs on any Python 3 environment

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| Tkinter | GUI framework (built-in) |
| Base64 | Encoding/decoding library (built-in) |

---

## 📁 Project Structure

```
secure-message-encryptor/
│
├── srm_project.py       # Main application file
└── README.md            # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed on your system
- No additional packages required — all libraries are part of Python's standard library

### Running the Application

1. **Clone or download** this repository
2. **Navigate** to the project directory
3. **Run** the script:

```bash
python srm_project.py
```

---

## 🧭 How to Use

1. **Enter your message** in the text area at the top
2. **Type the secret key** in the input field  
   *(Default key: `1234`)*
3. Click **ENCRYPT** to encode your message
4. Click **DECRYPT** to decode a Base64-encoded message
5. Click **RESET** to clear all fields

> ⚠️ **Note:** An incorrect or empty secret key will show an error and block access.

---

## 📸 Interface Preview

```
┌────────────────────────────────────────────┐
│     Encryption and Decryption Tool         │
├────────────────────────────────────────────┤
│  Enter the text for encryption/decryption  │
│  ┌──────────────────────────────────────┐  │
│  │  (Text input area)                   │  │
│  └──────────────────────────────────────┘  │
│         Enter secret key                   │
│         [  ++++++  ]                       │
│                                            │
│  [ ENCRYPT ]          [ DECRYPT ]          │
│           [   RESET   ]                    │
└────────────────────────────────────────────┘
```

---

## ⚠️ Limitations

- Uses **Base64 encoding**, which is not true cryptographic encryption. It is suitable for learning purposes only and should not be used to protect sensitive or confidential data.
- The secret key is **hardcoded** as `1234` — for real-world use, this should be replaced with a secure, user-defined or hashed password.
- Input must be **ASCII-compatible**; special characters outside the ASCII range may cause errors.

---

## 🔮 Future Improvements

- [ ] Replace Base64 with a real encryption algorithm (e.g., AES via `cryptography` library)
- [ ] Allow users to set a **custom secret key**
- [ ] Add **copy-to-clipboard** functionality for encrypted output
- [ ] Save encrypted messages to a `.txt` file
- [ ] Add a **dark/light theme toggle**

---

## 👨‍💻 Author

Developed as part of an academic project at **SRM Institute of Science and Technology**.

---

## 📄 License

This project is intended for educational purposes. Feel free to use, modify, and distribute with appropriate credit.
