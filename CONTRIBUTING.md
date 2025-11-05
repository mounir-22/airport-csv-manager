# Contributing to Airport CSV Manager

Thank you for your interest in contributing to Airport CSV Manager! This document provides guidelines and information for contributors.

## 🤝 Ways to Contribute

- **Bug Reports**: Found a bug? Please report it!
- **Feature Requests**: Have an idea for improvement? We'd love to hear it!
- **Code Contributions**: Submit pull requests with fixes or new features
- **Documentation**: Help improve docs, examples, and tutorials
- **Testing**: Test the application on different platforms and report issues

## 🐛 Reporting Issues

When reporting issues, please include:

1. **Environment Information**:
   - Operating System (Windows/macOS version)
   - Python version (if running from source)
   - Application version/commit hash

2. **Steps to Reproduce**:
   - Clear, step-by-step instructions
   - Sample data if relevant
   - Expected vs actual behavior

3. **Screenshots/Logs**:
   - Screenshots of errors or UI issues
   - Console output or error logs
   - Generated reports (if relevant)

## 💻 Development Setup

### Prerequisites
- Python 3.11+
- Git

### Getting Started
```bash
# Fork and clone the repository
git clone https://github.com/your-username/airport-csv-manager.git
cd airport-csv-manager

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install pytest pytest-cov black flake8 mypy

# Run the application
python src/app.py
```

### Project Structure
```
airport-csv-manager/
├── src/                    # Main source code
│   ├── app.py             # GUI application entry point
│   └── report_generator.py # Report generation logic
├── data/                  # Sample data and documentation
├── scripts/               # Build scripts and utilities
├── docs/                  # Documentation and screenshots
├── tests/                 # Test files (when added)
└── .github/              # GitHub Actions workflows
```

## 🔧 Development Guidelines

### Code Style
- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and reasonably sized

### Code Formatting
```bash
# Format code with black
black src/

# Check code style with flake8
flake8 src/

# Type checking with mypy
mypy src/
```

### Testing
```bash
# Run tests (when available)
pytest tests/

# Run with coverage
pytest --cov=src tests/
```

## 📝 Pull Request Process

1. **Fork the Repository**
   - Create a personal fork of the project
   - Create a feature branch from `main`

2. **Make Changes**
   - Write clear, focused commits
   - Follow the coding guidelines
   - Add tests for new functionality
   - Update documentation as needed

3. **Test Your Changes**
   - Test on your target platform(s)
   - Verify existing functionality still works
   - Test building executables if relevant

4. **Submit Pull Request**
   - Write a clear PR description
   - Reference any related issues
   - Include screenshots for UI changes
   - Be responsive to review feedback

### PR Description Template
```markdown
## Description
Brief description of the changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Other (please describe)

## Testing
- [ ] Tested on Windows
- [ ] Tested on macOS
- [ ] Tested executable building
- [ ] Added/updated tests

## Screenshots (if applicable)
Include screenshots of UI changes

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No breaking changes (or clearly documented)
```

## 🏗️ Building and Packaging

### Local Building
```bash
# Windows
.\scripts\dist_scripts\build-windows.ps1

# macOS
chmod +x scripts/dist_scripts/build-macos.sh
./scripts/dist_scripts/build-macos.sh
```

### CI/CD
- GitHub Actions automatically builds for Windows and macOS
- Artifacts are available for download from successful builds
- Releases are created automatically when tags are pushed

## 📋 Adding Features

### New CSV Operations
- Extend the GUI in `src/app.py`
- Add data processing logic
- Update tests and documentation

### Report Enhancements
- Modify `src/report_generator.py`
- Add new visualization types
- Ensure cross-platform compatibility

### UI Improvements
- Use Tkinter best practices
- Test on both Windows and macOS
- Consider accessibility and usability

## 🤔 Questions?

- **Technical Questions**: Open a GitHub Discussion
- **Bug Reports**: Use GitHub Issues
- **Feature Ideas**: Use GitHub Issues with the "enhancement" label

## 📄 License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.

## 🙏 Recognition

Contributors are recognized in:
- GitHub contributor statistics
- Release notes (for significant contributions)
- Special mentions in documentation

Thank you for helping make Airport CSV Manager better! 🛫