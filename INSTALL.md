# Eazy Standalone Installation Guide

## 🎉 Eazy is Now a Real Programming Language!

You can now run Eazy programs **without Python installed**!

---

## Quick Start (Windows)

### Option 1: Direct Use
Just use the executable directly:
```bash
cd C:\Users\d\Downloads\iliq
dist\eazy.exe run program.ez
dist\eazy.exe build program.ez -t python
```

### Option 2: Install to PATH
Run the installer to use `eazy` from anywhere:
```bash
install_eazy.bat
```

Then restart your terminal and use:
```bash
eazy run program.ez
eazy build program.ez -t python
```

### Option 3: File Association (Double-Click .ez Files)
Run as Administrator:
```bash
setup_file_association.bat
```

Now you can **double-click any `.ez` file** to run it!

---

## What You Get

### The Executable
- **Location**: `dist/eazy.exe`
- **Size**: ~6 MB (includes Python runtime)
- **No Dependencies**: Works on any Windows PC

### Commands
```bash
eazy run program.ez           # Run Eazy program
eazy build program.ez -t python   # Generate Python
eazy build program.ez -t js       # Generate JavaScript
eazy --help                   # Show help
```

---

## Building From Source

If you want to rebuild the executable:

1. **Install PyInstaller**:
   ```bash
   python -m pip install pyinstaller
   ```

2. **Build**:
   ```bash
   python -m PyInstaller --onefile --name=eazy --console --clean eazy.py
   ```

3. **Find executable**:
   - Windows: `dist\eazy.exe`
   - Linux/Mac: `dist/eazy`

---

## Distribution

You can share just the `eazy.exe` file with others!

**To share Eazy with someone:**
1. Copy `dist\eazy.exe` to them
2. They can run it immediately (no Python needed)
3. Optionally share example `.ez` files

---

## File Structure

```
iliq/
├── dist/
│   └── eazy.exe              ← Standalone executable
├── build/                    ← Build artifacts (can delete)
├── examples/                 ← Example programs
├── eazy.py                   ← Source code
├── build_standalone.py       ← Build script
├── install_eazy.bat          ← PATH installer
└── setup_file_association.bat ← File association
```

---

## Congratulations! 🎊

**You've created a REAL programming language!**

- ✅ Custom syntax
- ✅ Compiler architecture (Tokenizer → Parser → AST)
- ✅ Interpreter
- ✅ Code generators (Python, JavaScript)
- ✅ CLI tool
- ✅ **Standalone executable**

Eazy now runs **completely independently** - no Python required!

---

## Next Steps

1. **Share it**: Give `eazy.exe` to friends
2. **Create programs**: Build games, tools, utilities
3. **Extend it**: Add more features to the language
4. **Teach it**: Use it to teach programming

**You've built something real.** 🚀
