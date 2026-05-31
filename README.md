# 🚀 Autorun

A lightweight Python auto-reloader inspired by **nodemon**.

Automatically restarts your Python script whenever the file changes.

---

## ✨ Features

- 🔄 Auto-restart Python files on save
- ⚡ Fast and lightweight
- 🖥️ Works from any terminal
- 📦 Installable using pip
- 🛠️ One-time setup command
- 🧹 Clears terminal before each restart
- 🛑 Stops previous process automatically

---

# 📋 Requirements

- Python 3.9+
- pip

Verify:

```bash
python --version
pip --version
```

---

# 📦 Installation

Install directly from GitHub:

```bash
pip install git+https://github.com/YOUR_USERNAME/autorun_tool.git
```

---

# ⚙️ Setup

After installation, run:

```bash
autorun-setup
```

This command automatically:

- Detects where `autorun.exe` is installed
- Adds the Scripts folder to your User PATH
- Prevents duplicate PATH entries
- Verifies the setup
- Displays useful information

Example output:

```text
PATH updated successfully.
Added:
C:\Users\User\AppData\Local\Python\pythoncore-3.14-64\Scripts

Restart your terminal.
```

---

# 🔄 Restart Terminal

Close and reopen:

- PowerShell
- CMD
- VS Code Terminal
- PyCharm Terminal

---

# ✅ Verify Installation

Run:

```bash
autorun --help
```

Expected output:

```text
usage: autorun [-h] file

Auto-restart Python script on file changes
```

---

# 🚀 Quick Start

Create a file:

## test.py

```python
print("Version 1")
```

Run:

```bash
autorun test.py
```

Output:

```text
Running: test.py

Version 1
```

---

# 🔄 Auto Reload Example

Change:

```python
print("Version 1")
```

to:

```python
print("Version 2")
```

Save the file.

Output:

```text
File changed. Reloading...

Running: test.py

Version 2
```

---

# 📂 Usage

Run a Python file:

```bash
autorun app.py
```

Using an absolute path:

```bash
autorun "D:\Projects\Python\app.py"
```

---

# 📖 Commands

### Show Help

```bash
autorun --help
```

### Setup Environment

```bash
autorun-setup
```

---

# ⚠️ Troubleshooting

## autorun command not found

Run:

```bash
autorun-setup
```

Then restart your terminal.

---

## Verify package installation

```bash
pip show autorun-dev
```

Expected:

```text
Name: autorun-dev
Version: 1.0.0
```

---

## File not found

Example:

```bash
autorun abc.py
```

Output:

```text
Error: 'abc.py' not found.
```

---

## Unsupported file

Example:

```bash
autorun index.html
```

Output:

```text
Error: Only Python files are supported.
```

---

# 🛠️ Development Setup

Clone repository:

```bash
git clone https://github.com/YOUR_USERNAME/autorun_tool.git
```

Enter project:

```bash
cd autorun_tool
```

Install editable version:

```bash
pip install -e .
```

Run setup:

```bash
autorun-setup
```

Verify:

```bash
autorun --help
```

---

# 📌 Typical Installation Flow

## Step 1

Install:

```bash
pip install git+https://github.com/arpan-sadhak/Autorun_tool.git
```

## Step 2

Setup:

```bash
autorun-setup
```

## Step 3

Restart terminal.

## Step 4

Use:

```bash
autorun main.py
```

---

# 🏗️ Project Structure

```text
autorun_tool/
│
├── autorun/
│   ├── __init__.py
│   ├── cli.py
│   ├── core.py
│   └── setup_env.py
│
├── setup.py
├── pyproject.toml
├── README.md
└── LICENSE
```

---

# 🤝 Contributing

Contributions are welcome.

Feel free to:

- Open Issues
- Submit Pull Requests
- Suggest Features

---

# 📄 License

MIT License

---

# ⭐ Support

If you find this project useful, consider giving the repository a star.