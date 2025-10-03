# 🚀 Deployment Guide

Complete step-by-step guide for deploying your Calculator project with automated testing.

## 📋 Prerequisites

- GitHub repository with your code
- GitHub Actions enabled
- Python 3.8+ installed locally

## 🔧 Step 1: Local Testing

### Test Your Deployment Locally

```bash
# Run the deployment checker
python deploy.py

# Test the web server locally
python deploy.py serve

# Open browser to http://localhost:8000
```

### Manual Testing Commands

```bash
# Run all tests
python -m unittest discover -s tests -p "test_*.py" -v

# Run security tests
python -m unittest tests.test_security_final -v

# Start web server
cd web
python server.py
```

## 🌐 Step 2: GitHub Pages Setup

### Enable GitHub Pages

1. **Go to your GitHub repository**
2. **Click "Settings" tab**
3. **Scroll to "Pages" section**
4. **Under "Source" select "GitHub Actions"**
5. **Save the settings**

### Repository Settings

```
Repository → Settings → Pages
Source: GitHub Actions
```

## 🚀 Step 3: Deploy to GitHub

### Commit and Push

```bash
# Add all files
git add .

# Commit changes
git commit -m "Add complete deployment with GitHub Pages"

# Push to GitHub
git push origin main
```

### What Happens Automatically

1. **GitHub Actions triggers** on push
2. **Tests run** (Unit + Security)
3. **Security scan** (Bandit + Safety)
4. **Multi-version testing** (Python 3.8-3.12)
5. **Deployment triggers** (if tests pass)
6. **GitHub Pages updates** automatically

## 📊 Step 3: Monitor Deployment

### Check Deployment Status

1. **GitHub Actions Tab** → View test results
2. **GitHub Pages Tab** → View deployment status
3. **Live Application** → Test functionality

### URLs to Check

- **Actions**: `https://github.com/your-username/your-repo/actions`
- **Pages**: `https://github.com/your-username/your-repo/settings/pages`
- **Live App**: `https://your-username.github.io/your-repo-name`

## 🔧 Step 4: Test Your Deployment

### Web Interface Testing

1. **Open your live URL**
2. **Test calculator functions**
3. **Check error handling**
4. **Verify security features**

### API Testing

```bash
# Test API endpoints
curl "https://your-username.github.io/your-repo-name/api/add?a=5&b=3"
curl "https://your-username.github.io/your-repo-name/api/divide?a=10&b=2"
```

### Expected API Response

```json
{
  "operation": "add",
  "a": 5,
  "b": 3,
  "result": 8,
  "status": "success"
}
```

## 🛡️ Step 5: Security Verification

### Security Features to Test

- ✅ **Input validation** - Try invalid inputs
- ✅ **Division by zero** - Test error handling
- ✅ **Large numbers** - Test overflow protection
- ✅ **Error messages** - Check for information leakage

### Security Test Commands

```bash
# Run security tests locally
python -m unittest tests.test_security_final -v

# Run security scan
bandit -r src/

# Check dependencies
safety check
```

## 🔄 Step 6: Continuous Deployment

### Automatic Updates

Your deployment will automatically update when:
- ✅ **Code is pushed** to main branch
- ✅ **All tests pass** (Unit + Security)
- ✅ **Security scan passes**
- ✅ **Multi-version testing** succeeds

### Manual Deployment

```bash
# Trigger manual deployment
git commit --allow-empty -m "Trigger deployment"
git push origin main
```

## 🐛 Troubleshooting

### Common Issues

1. **Tests Failing**
   ```bash
   # Run tests locally first
   python -m unittest discover -s tests -p "test_*.py" -v
   ```

2. **GitHub Pages Not Working**
   - Check repository settings
   - Verify GitHub Actions permissions
   - Check workflow logs

3. **API Not Responding**
   - Check browser console for errors
   - Verify CORS settings
   - Test endpoints individually

### Debug Commands

```bash
# Check deployment files
python deploy.py check

# Run specific tests
python -m unittest tests.test_calculator -v

# Test web server
cd web && python server.py
```

## 📈 Monitoring

### GitHub Actions Dashboard

- **Workflow Runs** → View test execution
- **Security Scanning** → Check vulnerability reports
- **Deployment Status** → Monitor deployment progress

### Live Application Monitoring

- **Web Interface** → Test user experience
- **API Endpoints** → Verify functionality
- **Error Handling** → Check security features

## 🎯 Success Criteria

Your deployment is successful when:

- ✅ **All tests pass** in GitHub Actions
- ✅ **Security scan passes** with no vulnerabilities
- ✅ **GitHub Pages deploys** successfully
- ✅ **Web interface works** correctly
- ✅ **API endpoints respond** properly
- ✅ **Error handling works** as expected

## 🚀 Next Steps

1. **Monitor** your deployment
2. **Test** all functionality
3. **Share** your live application
4. **Iterate** based on feedback
5. **Scale** with additional features

Your calculator is now fully deployed with automated testing and security! 🎉
