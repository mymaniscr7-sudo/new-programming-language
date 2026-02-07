# Quick Start Guide - Eazy Standalone

## The executable is ready at: `C:\Users\d\Downloads\iliq\dist\eazy.exe`

## How to Use It:

### Option 1: Full Path (Works Right Now)
```powershell
cd C:\Users\d\Downloads\iliq
dist\eazy.exe run examples\adventure.ez
dist\eazy.exe build hello.ez -t python
```

### Option 2: Add to PATH (Use 'eazy' from anywhere)
```powershell
# Run this in PowerShell as Administrator:
$env:Path += ";C:\Users\d\Downloads\iliq\dist"
[Environment]::SetEnvironmentVariable("Path", $env:Path, [System.EnvironmentVariableTarget]::User)

# Then restart PowerShell and use:
eazy run program.ez
```

### Option 3: Copy to Windows Directory
```powershell
# Copy to a system directory:
copy C:\Users\d\Downloads\iliq\dist\eazy.exe C:\Windows\

# Then use from anywhere:
eazy run program.ez
```

## Quick Test:
```powershell
cd C:\Users\d\Downloads\iliq
dist\eazy.exe --help
```

## Examples to Try:
```powershell
cd C:\Users\d\Downloads\iliq
dist\eazy.exe run examples\adventure.ez
dist\eazy.exe run examples\calculator.ez
dist\eazy.exe build hello.ez -t python
```

---

**Your language is REAL and WORKING!** 🚀
