Param(
    [string] $EnvName = "airport-build",
    [string] $PythonExe = "python"
)

Write-Host "Creating virtual environment and installing dependencies..."
& $PythonExe -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
# Install pyinstaller (use pinned versions if you want)
pip install pyinstaller
# Install other dependencies (use a trimmed file without pywin32 if present)
if (Test-Path .\pinned-requirements.txt) {
    # pinned-requirements.txt may contain a surrounding code fence or extra text.
    # Create a clean requirements file by excluding lines starting with ``` and any empty lines.
    Get-Content .\pinned-requirements.txt | Where-Object { $_ -and ($_ -notmatch '^```') } | Where-Object { $_ -notmatch '^\s*$' } | Where-Object { $_ -notmatch 'pywin32' } | Set-Content .\req-build.txt
    try {
        pip install -r .\req-build.txt
    } catch {
        Write-Host "Warning: pip install -r req-build.txt failed. Continuing; you can inspect req-build.txt to install manually. Error: $_"
    }
}

Write-Host "Running PyInstaller..."
# Use the pyinstaller executable inside the virtualenv and pass arguments as an array (PowerShell-safe)
$pyinstallerPath = Join-Path -Path $PWD -ChildPath ".venv\Scripts\pyinstaller.exe"
if (-not (Test-Path $pyinstallerPath)) {
    Write-Host "pyinstaller not found in venv, installing..."
    pip install pyinstaller
}


# Build argument list for PyInstaller, only include --add-data for existing files
$args = @('--noconfirm','--clean','--windowed','--name','AirportReport')

$addData = @()
if (Test-Path .\file.csv) { $addData += '--add-data'; $addData += 'file.csv;.' }
if (Test-Path .\ss.csv)   { $addData += '--add-data'; $addData += 'ss.csv;.' }
if (Test-Path .\fonts\Arial.ttf) { $addData += '--add-data'; $addData += '.\\fonts\\Arial.ttf;fonts' }

$args += $addData
$args += 'app.py'

Write-Host "pyinstaller arguments:" $args
& $pyinstallerPath @args

Write-Host "Build finished. Find output in the 'dist' folder. Test the .exe inside dist\AirportReport\" 
