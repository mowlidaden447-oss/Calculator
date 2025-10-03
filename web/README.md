# 🚀 Calculator Web Application

This is the web interface for the Calculator project with automated testing and deployment.

## 🌐 Live Demo

The application is automatically deployed to GitHub Pages when tests pass:
- **URL**: https://your-username.github.io/your-repo-name
- **Status**: Automatically updated on successful tests

## 🛠️ Local Development

### Option 1: Static Files Only
```bash
# Simply open index.html in your browser
open web/index.html
```

### Option 2: Python Web Server
```bash
# Run the Python web server
cd web
python server.py

# Or specify a custom port
python server.py 8080
```

Then visit: http://localhost:8000

## 🔧 API Endpoints

The server provides REST API endpoints:

### Basic Operations
- `GET /api/add?a=5&b=3` - Addition
- `GET /api/subtract?a=5&b=3` - Subtraction  
- `GET /api/multiply?a=5&b=3` - Multiplication
- `GET /api/divide?a=10&b=2` - Division

### Advanced Operations
- `GET /api/power?a=2&b=3` - Power (2^3)
- `GET /api/factorial?a=5` - Factorial (5!)
- `GET /api/is_even?a=4` - Even check

### Example API Response
```json
{
  "operation": "add",
  "a": 5,
  "b": 3,
  "result": 8,
  "status": "success"
}
```

## 🔒 Security Features

- ✅ Input validation
- ✅ Division by zero protection
- ✅ Error handling
- ✅ CORS enabled
- ✅ JSON API responses

## 🚀 Deployment Process

1. **Code Push** → Triggers GitHub Actions
2. **Tests Run** → Unit tests + Security tests
3. **Tests Pass** → Triggers deployment
4. **Deploy** → Updates GitHub Pages
5. **Live** → Application is available

## 📊 Monitoring

- **GitHub Actions**: View test results
- **GitHub Pages**: View deployment status
- **Security**: Automated vulnerability scanning

## 🛡️ Security Testing

The deployment includes comprehensive security testing:
- Input validation
- Error handling
- Overflow protection
- Memory exhaustion protection
- Division by zero protection
