# Changelog

All notable changes to Airport CSV Manager will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial release of Airport CSV Manager
- Cross-platform desktop application for CSV data management
- Styled report generation with PNG output
- Portable executable packaging for Windows and macOS
- GitHub Actions CI/CD for automated builds

### Features
- **GUI Application**: Tkinter-based interface for CSV editing
- **Report Generation**: Create styled, professional reports as images
- **Path Resolution**: Smart path handling for both development and packaged modes
- **Cross-Platform**: Works on Windows and macOS
- **Self-Contained**: All dependencies bundled in executables
- **Sample Data**: Includes airport operations safety tracking data

### Technical
- **Framework**: Python 3.11+ with Tkinter GUI
- **Dependencies**: Pandas, Pillow, Matplotlib, Plotly
- **Packaging**: PyInstaller for executable creation
- **CI/CD**: GitHub Actions with automatic artifact generation
- **Architecture**: Modular design with separate GUI and report generation

## [1.0.0] - 2025-01-10

### Added
- Initial public release
- Complete feature set for airport CSV data management
- Documentation and examples
- MIT License for open source distribution

### Security
- No sensitive data included in repository
- Anonymized sample data for testing
- Secure build process with GitHub Actions

---

## Version History

### Upcoming Features (Roadmap)
- [ ] Excel file support (.xlsx)
- [ ] Multiple report templates
- [ ] Data validation and cleanup tools
- [ ] Plugin system for custom reports
- [ ] Dark mode UI theme
- [ ] Automated data backup features

### Known Issues
- None currently reported

---

## Release Process

1. Update version in relevant files
2. Update this CHANGELOG.md
3. Create and push a new tag: `git tag v1.0.0 && git push origin v1.0.0`
4. GitHub Actions will automatically create a release with binaries
5. Update release notes on GitHub if needed

## Support

For questions about specific versions or changes:
- Check the [Issues](https://github.com/your-username/airport-csv-manager/issues) page
- Review [Documentation](docs/) for detailed information
- See [Contributing Guidelines](CONTRIBUTING.md) for development info