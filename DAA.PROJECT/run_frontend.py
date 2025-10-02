#!/usr/bin/env python3
"""
Launch script for the DAA Algorithms Visualization Frontend
"""

import sys
import os
import subprocess
import webbrowser
import time
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed."""
    try:
        import flask
        import flask_cors
        print("✅ Flask dependencies found")
        return True
    except ImportError as e:
        print(f"❌ Missing dependencies: {e}")
        print("Installing required packages...")
        
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("✅ Dependencies installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install dependencies")
            return False

def main():
    """Main function to launch the frontend."""
    print("🚀 DAA Algorithms Visualization Frontend")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("frontend/app.py").exists():
        print("❌ Please run this script from the DAA.PROJECT root directory")
        sys.exit(1)
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Cannot start without required dependencies")
        sys.exit(1)
    
    # Set environment variables
    os.environ["FLASK_APP"] = "frontend/app.py"
    os.environ["FLASK_ENV"] = "development"
    
    print("\n📊 Starting the web server...")
    print("🌐 The application will be available at: http://localhost:5000")
    print("📱 Mobile-friendly responsive design included")
    print("⚡ Real-time algorithm visualization and performance analysis")
    print("\n🔧 Features available:")
    print("   • Interactive Sorting Algorithm Visualization")
    print("   • Searching Algorithm Demonstrations") 
    print("   • Data Structure Operations")
    print("   • Dynamic Programming Problem Solver")
    print("   • Performance Comparison Dashboard")
    print("   • Real-time Complexity Analysis")
    
    print("\n" + "=" * 50)
    print("🎯 Ready to explore algorithms!")
    print("💡 Tip: Try the sorting visualization first - it's amazing!")
    print("=" * 50)
    
    # Launch browser after a short delay
    def open_browser():
        time.sleep(2)
        webbrowser.open("http://localhost:5000")
    
    import threading
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Change to frontend directory and run the app
    os.chdir("frontend")
    
    try:
        # Import and run the Flask app
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
    except KeyboardInterrupt:
        print("\n👋 Shutting down the server...")
        print("Thanks for exploring algorithms with us!")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
