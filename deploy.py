#!/usr/bin/env python3
"""
Deployment script for the Calculator project.
This script helps with local testing and deployment preparation.
"""

import os
import sys
import subprocess
import json
import webbrowser
from pathlib import Path

class CalculatorDeployer:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.web_dir = self.project_root / "web"
        self.src_dir = self.project_root / "src"
        self.tests_dir = self.project_root / "tests"
        
    def run_tests(self):
        """Run all tests before deployment."""
        print("🧪 Running tests...")
        
        try:
            # Run unit tests
            result = subprocess.run([
                sys.executable, "-m", "unittest", "discover", 
                "-s", str(self.tests_dir), "-p", "test_*.py", "-v"
            ], capture_output=True, text=True, cwd=self.project_root)
            
            if result.returncode != 0:
                print("❌ Unit tests failed!")
                print(result.stdout)
                print(result.stderr)
                return False
                
            # Run security tests
            result = subprocess.run([
                sys.executable, "-m", "unittest", 
                str(self.tests_dir / "test_security_final"), "-v"
            ], capture_output=True, text=True, cwd=self.project_root)
            
            if result.returncode != 0:
                print("❌ Security tests failed!")
                print(result.stdout)
                print(result.stderr)
                return False
                
            print("✅ All tests passed!")
            return True
            
        except Exception as e:
            print(f"❌ Test execution failed: {e}")
            return False
    
    def start_local_server(self, port=8000):
        """Start local development server."""
        print(f"🚀 Starting local server on port {port}...")
        
        try:
            # Change to web directory
            os.chdir(self.web_dir)
            
            # Start server
            subprocess.run([sys.executable, "server.py", str(port)])
            
        except KeyboardInterrupt:
            print("\n👋 Server stopped")
        except Exception as e:
            print(f"❌ Server failed to start: {e}")
    
    def open_browser(self, url="http://localhost:8000"):
        """Open browser to the application."""
        try:
            webbrowser.open(url)
            print(f"🌐 Opening browser to {url}")
        except Exception as e:
            print(f"❌ Failed to open browser: {e}")
    
    def check_deployment_files(self):
        """Check if all deployment files exist."""
        print("📋 Checking deployment files...")
        
        required_files = [
            ".github/workflows/python-tests.yml",
            ".github/workflows/pages.yml",
            "web/index.html",
            "web/server.py",
            "web/status.js",
            "requirements.txt"
        ]
        
        missing_files = []
        for file_path in required_files:
            full_path = self.project_root / file_path
            if not full_path.exists():
                missing_files.append(file_path)
        
        if missing_files:
            print("❌ Missing deployment files:")
            for file in missing_files:
                print(f"  - {file}")
            return False
        
        print("✅ All deployment files present!")
        return True
    
    def generate_deployment_info(self):
        """Generate deployment information."""
        info = {
            "project_name": "Calculator with Automated Testing",
            "features": [
                "Automated Testing with GitHub Actions",
                "Security Testing & Vulnerability Scanning", 
                "Multi-version Python Testing (3.8-3.12)",
                "Automatic Deployment to GitHub Pages",
                "Web Interface with Real-time Calculator",
                "REST API Endpoints",
                "Input Validation & Error Handling",
                "Division by Zero Protection",
                "Overflow & Memory Protection"
            ],
            "deployment_url": "https://your-username.github.io/your-repo-name",
            "local_url": "http://localhost:8000",
            "api_endpoints": [
                "/api/add",
                "/api/subtract", 
                "/api/multiply",
                "/api/divide",
                "/api/power",
                "/api/factorial",
                "/api/is_even"
            ]
        }
        
        return info
    
    def deploy(self):
        """Main deployment process."""
        print("🚀 Calculator Deployment Process")
        print("=" * 50)
        
        # Check files
        if not self.check_deployment_files():
            return False
        
        # Run tests
        if not self.run_tests():
            print("❌ Deployment aborted - tests failed")
            return False
        
        # Generate info
        info = self.generate_deployment_info()
        
        print("\n📊 Deployment Information:")
        print(f"Project: {info['project_name']}")
        print(f"Local URL: {info['local_url']}")
        print(f"Deployment URL: {info['deployment_url']}")
        
        print("\n🔧 Next Steps:")
        print("1. Commit and push your changes:")
        print("   git add .")
        print("   git commit -m 'Add deployment configuration'")
        print("   git push origin main")
        print("\n2. Enable GitHub Pages in repository settings")
        print("\n3. Watch the deployment in GitHub Actions")
        
        return True

def main():
    """Main function."""
    deployer = CalculatorDeployer()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "test":
            deployer.run_tests()
        elif command == "serve":
            port = int(sys.argv[2]) if len(sys.argv) > 2 else 8000
            deployer.start_local_server(port)
        elif command == "check":
            deployer.check_deployment_files()
        elif command == "info":
            info = deployer.generate_deployment_info()
            print(json.dumps(info, indent=2))
        else:
            print("❌ Unknown command. Use: test, serve, check, or info")
    else:
        deployer.deploy()

if __name__ == "__main__":
    main()
