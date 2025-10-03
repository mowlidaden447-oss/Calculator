# Calculator Test Project

A simple Python calculator with comprehensive test coverage and GitHub Actions automation.

## Features

- Basic arithmetic operations (add, subtract, multiply, divide)
- Advanced functions (factorial, even number detection)
- Comprehensive test suite using unittest
- Automated testing with GitHub Actions

## Project Structure

```
├── src/
│   └── calculator.py          # Calculator functions
├── tests/
│   └── test_calculator.py    # Test cases
├── .github/
│   └── workflows/
│       └── python-tests.yml  # GitHub Actions workflow
└── requirements.txt          # Dependencies
```

## GitHub Automation Setup

This project includes GitHub Actions automation that will:

1. **Automatically run tests** on every push and pull request
2. **Test across multiple Python versions** (3.8, 3.9, 3.10, 3.11, 3.12)
3. **Run on Ubuntu** for consistent testing environment
4. **Install dependencies** automatically
5. **Execute both unittest and pytest** for comprehensive testing

### How to Set Up GitHub Automation

1. **Create a GitHub Repository:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit with calculator and tests"
   git branch -M main
   git remote add origin https://github.com/yourusername/your-repo-name.git
   git push -u origin main
   ```

2. **The workflow will automatically:**
   - Trigger on every push to main branch
   - Trigger on every pull request to main branch
   - Run tests across multiple Python versions
   - Show test results in the GitHub Actions tab

3. **View Results:**
   - Go to your repository on GitHub
   - Click on the "Actions" tab
   - See the workflow runs and test results

## Running Tests Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run tests with unittest
python -m unittest discover -s tests -p "test_*.py" -v

# Run tests with pytest
pytest tests/ -v

# Run tests with coverage
pytest tests/ --cov=src --cov-report=html
```

## Test Coverage

The test suite covers:
- ✅ Basic arithmetic operations
- ✅ Edge cases (division by zero, negative numbers)
- ✅ Error handling
- ✅ Boundary conditions
- ✅ All calculator functions

## GitHub Actions Features

- **Multi-version testing**: Tests run on Python 3.8 through 3.12
- **Automatic dependency installation**
- **Both unittest and pytest execution**
- **Ubuntu environment** for consistent results
- **Real-time feedback** on code changes
- **Automatic deployment** to GitHub Pages when tests pass
- **Security scanning** with Bandit and Safety
- **Web interface** with live calculator demo

## 🚀 Deployment

### Automatic Deployment
The application is automatically deployed to GitHub Pages when:
- ✅ All tests pass
- ✅ Security tests pass
- ✅ Code is pushed to main branch

### Live Demo
- **Web Interface**: https://your-username.github.io/your-repo-name
- **API Endpoints**: Available for programmatic access
- **Real-time Updates**: Deploys automatically on successful tests

### Local Development
```bash
# Run local web server
cd web
python server.py

# Or open static files
open web/index.html
```
