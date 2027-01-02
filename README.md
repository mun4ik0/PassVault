# PassVault
A desktop password manager featuring local vault encryption, an event log, and a built-in password generator, written in Python using PySide6.

## System Requirements

* **OS:** Windows 10/11 (cross-platform codebase, can also run on Linux/macOS)
* **Python:** 3.10 or higher (3.11 / 3.12 recommended)
* **RAM:** 256 MB minimum
* **Disk Space:** ~300 MB (including virtual environment and PySide6 dependencies)

## Implemented Features
* **Vault & Access:**
  * User registration and login via a master password.
  * Separate vault directory for each user (derived from the username hash).
  * Local encryption of the credential database.
* **Record Management:**
  * Add, view, and delete credentials (title, username, password).
  * Copy username and password to the clipboard with a single click.
* **Password Generator:**
  * Adjustable password length.
  * Character set selection: uppercase and lowercase letters, digits, and special symbols.
  * Insert the generated password directly into the new record form.
* **UI & Localization:**
  * Dark theme using QSS stylesheets and `QtAwesome` icons.
  * Russian and English language support (`system_strings.json`).


## Project Structure

```text
PassVault/
├── GUI/
│   ├── styles/
│   │   └── style.qss
│   ├── ActionInputField.py
│   ├── AddRecordMenu.py
│   ├── CardMenu.py
│   ├── DatabaseMenu.py
│   ├── GenerateMenu.py
│   ├── HandCursorFilter.py
│   ├── LoginDialog.py
│   ├── LogMenu.py
│   └── MainWindow.py
├── tests/
│   ├── test_database.py
│   ├── test_encrypt.py
│   ├── test_storage.py
│   └── test_vault.py
├── utils/
│   ├── generate.py
│   ├── localization.py
│   └── qss_loader.py
├── database.py
├── encrypt.py
├── exceptions.py
├── logger.py
├── main.pyw
├── pyproject.toml
├── storage.py
├── system_strings.json
└── vault.py

```

## Tech Stack

* **Python 3.10+**
* **PySide6**
* **QtAwesome**
* **cryptography** (`Fernet`)
* **argon2-cffi** (`Argon2id`)
* **pytest**

## Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/mun4ik0/PassVault.git
   cd PassVault
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
   *(On Linux / macOS: `source .venv/bin/activate`)*

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python main.pyw
   ```
## Testing

Unit tests are written with `pytest` and cover the core logic (`database.py`, `encrypt.py`, `storage.py`, `vault.py`).

Run the test suite:
```bash
pytest -v
```


## Screenshots
![Login menu (log in)](assets/LoginDialog_login.jpg)
![Login menu (sign up)](assets/LoginDialog_signup.jpg)
![Database menu](assets/DatabaseMenu.jpg)
![Log menu](assets/LogMenu.jpg)
![Entry addition menu](assets/AddRecordMenu.jpg)
![Password generation menu](assets/GenerateMenu.jpg)