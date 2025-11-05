# Airport CSV Manager 🛫

A desktop application for managing and visualizing airport CSV data with an intuitive GUI and automated report generation.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS-lightgrey.svg)

## ✨ Features

- **Interactive CSV Editor**: Edit airport data with a user-friendly Tkinter GUI
- **Styled Report Generation**: Create beautiful, professional reports as PNG images
- **Cross-Platform**: Runs on Windows and macOS
- **Portable Executables**: No Python installation required for end users
- **Self-Contained**: All dependencies bundled, works from any location
- **Automated Building**: GitHub Actions CI/CD for Windows and macOS builds

## 🚀 Quick Start

### Download Pre-built Executables

1. Go to [Releases](../../releases)
2. Download the latest version for your platform:
   - `windows-dist.zip` for Windows
   - `macos-dist.zip` for macOS
3. Extract and run `AirportReport.exe` (Windows) or `AirportReport.app` (macOS)

### Run from Source

```bash
# Clone the repository
git clone https://github.com/your-username/airport-csv-manager.git
cd airport-csv-manager

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python src/app.py
```

## 📸 Screenshots

### Main Interface
![Main Interface](docs/screenshots/main-interface.png)

### Report Generation
![Report Example](docs/screenshots/sample-report.png)

## 🛠️ Building Executables

### Windows
```powershell
# Run the automated build script
.\scripts\dist_scripts\build-windows.ps1

# Output will be in dist/AirportReport/
```

### macOS
```bash
# Run the automated build script
chmod +x scripts/dist_scripts/build-macos.sh
./scripts/dist_scripts/build-macos.sh

# Output will be in dist/AirportReport/
```

### GitHub Actions (Automatic)
Push to `main` branch to trigger automatic builds for both platforms. Artifacts are available in the Actions tab.

## 📁 Project Structure

```
airport-csv-manager/
├── src/                    # Source code
│   ├── app.py             # Main application
│   └── report_generator.py # Report generation logic
├── data/                  # Sample data files
│   └── sample_data.csv    # Example airport data
├── scripts/               # Build and utility scripts
│   └── dist_scripts/      # Platform-specific build scripts
├── docs/                  # Documentation and screenshots
├── .github/              # GitHub Actions workflows
├── requirements.txt      # Python dependencies
├── requirements-mac.txt  # macOS-specific dependencies
└── README.md            # This file
```

## 📋 Requirements

### Runtime (End Users)
- No requirements! Pre-built executables are fully self-contained.

### Development
- Python 3.11+
- Required packages (see `requirements.txt`):
  - `pandas` - Data manipulation
  - `Pillow` - Image processing for reports
  - `matplotlib` - Plotting (optional)
  - `tkinter` - GUI framework (usually included with Python)

### Building
- `PyInstaller` - Creating executables
- Platform-specific tools for code signing (optional)

## 🎯 Usage

### Main Application
1. **Launch**: Run the executable or `python src/app.py`
2. **Edit Data**: Use the GUI to view and modify airport CSV data
3. **Generate Reports**: Click the report button to create styled visualizations
4. **Save**: All changes and reports are saved automatically

### Report Generation
```python
from src.report_generator import generate_report

# Generate a report programmatically
generate_report(
    title="Airport Data Analysis",
    output_path="my_report.png"
)
```

## 🔧 Configuration

The application uses the following data sources:
- `data/sample_data.csv` - Main airport data (bundled with executable)
- Reports are saved to the same directory as the executable

### Data Format
CSV files should contain airport information with columns like:
- Airport codes, names, locations
- Operational data, statistics
- Any additional fields will be displayed in the GUI

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Development Setup
1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

### Reporting Issues
- Use the [Issues](../../issues) tab
- Include your OS, Python version, and error messages
- Provide steps to reproduce the problem

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🏗️ Technical Details

### Architecture
- **GUI**: Tkinter for cross-platform compatibility
- **Data Processing**: Pandas for CSV manipulation
- **Image Generation**: Pillow for report creation
- **Packaging**: PyInstaller for executable creation

### Path Resolution
The application uses smart path resolution to work in both development and packaged environments:
- Development: Uses relative paths from source directory
- Packaged: Uses PyInstaller's `sys._MEIPASS` for bundled resources

### Cross-Platform Considerations
- File paths use `pathlib.Path` for cross-platform compatibility
- Platform-specific build scripts handle dependencies
- GitHub Actions automatically builds for both Windows and macOS

## 🔄 Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history and changes.

## 📞 Support

- **Documentation**: Check the [docs/](docs/) folder
- **Issues**: Use GitHub Issues for bug reports
- **Discussions**: Use GitHub Discussions for questions

## 🙏 Acknowledgments

- Built with [PyInstaller](https://pyinstaller.readthedocs.io/) for executable packaging
- Uses [Pandas](https://pandas.pydata.org/) for data manipulation
- GUI created with [Tkinter](https://docs.python.org/3/library/tkinter.html)
- CI/CD powered by [GitHub Actions](https://github.com/features/actions)

---

**Made with ❤️ for the aviation community**