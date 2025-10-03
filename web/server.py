#!/usr/bin/env python3
"""
Simple web server for the calculator application.
This can be used for local testing or as a fallback deployment option.
"""

import http.server
import socketserver
import os
import sys
import json
from urllib.parse import urlparse, parse_qs

# Add src directory to path for calculator functions
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

try:
    from calculator import add, subtract, multiply, divide, is_even, factorial, power
except ImportError:
    print("Warning: Calculator module not found. Using fallback functions.")
    # Fallback functions if calculator module is not available
    def add(a, b): return a + b
    def subtract(a, b): return a - b
    def multiply(a, b): return a * b
    def divide(a, b): 
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    def is_even(number): return number % 2 == 0
    def factorial(n):
        if n < 0:
            raise ValueError("Factorial is not defined for negative numbers")
        if n == 0 or n == 1:
            return 1
        return n * factorial(n - 1)
    def power(base, exponent):
        if exponent < 0:
            raise ValueError("Negative exponents not supported")
        if exponent == 0:
            return 1
        result = 1
        for _ in range(exponent):
            result *= base
        return result

class CalculatorHandler(http.server.SimpleHTTPRequestHandler):
    """Custom handler for calculator API endpoints."""
    
    def do_GET(self):
        """Handle GET requests."""
        if self.path.startswith('/api/'):
            self.handle_api_request()
        else:
            # Serve static files
            super().do_GET()
    
    def do_POST(self):
        """Handle POST requests."""
        if self.path.startswith('/api/'):
            self.handle_api_request()
        else:
            self.send_error(404, "Not Found")
    
    def handle_api_request(self):
        """Handle API requests for calculator operations."""
        try:
            # Parse the URL
            parsed_url = urlparse(self.path)
            path_parts = parsed_url.path.split('/')
            
            if len(path_parts) < 3:
                self.send_error(400, "Invalid API endpoint")
                return
            
            operation = path_parts[2]
            
            # Get parameters from query string or POST data
            if self.command == 'GET':
                params = parse_qs(parsed_url.query)
            else:
                content_length = int(self.headers.get('Content-Length', 0))
                post_data = self.rfile.read(content_length)
                params = parse_qs(post_data.decode('utf-8'))
            
            # Extract parameters
            try:
                a = float(params.get('a', [0])[0])
                b = float(params.get('b', [0])[0])
            except (ValueError, IndexError):
                self.send_error(400, "Invalid parameters")
                return
            
            # Perform calculation
            result = self.calculate(operation, a, b)
            
            # Send response
            response = {
                'operation': operation,
                'a': a,
                'b': b,
                'result': result,
                'status': 'success'
            }
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode('utf-8'))
            
        except Exception as e:
            # Send error response
            error_response = {
                'status': 'error',
                'message': str(e)
            }
            
            self.send_response(400)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(error_response).encode('utf-8'))
    
    def calculate(self, operation, a, b):
        """Perform calculator operations."""
        operations = {
            'add': add,
            'subtract': subtract,
            'multiply': multiply,
            'divide': divide,
            'power': power,
            'factorial': lambda x, y: factorial(int(x)),
            'is_even': lambda x, y: is_even(int(x))
        }
        
        if operation not in operations:
            raise ValueError(f"Unknown operation: {operation}")
        
        if operation in ['factorial', 'is_even']:
            return operations[operation](a, b)
        else:
            return operations[operation](a, b)
    
    def end_headers(self):
        """Add CORS headers."""
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

def run_server(port=8000):
    """Run the calculator web server."""
    handler = CalculatorHandler
    
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"🚀 Calculator server running at http://localhost:{port}")
        print(f"📊 API endpoints available at http://localhost:{port}/api/")
        print(f"🌐 Web interface at http://localhost:{port}/")
        print("Press Ctrl+C to stop the server")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n👋 Server stopped")

if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    run_server(port)
