"""
HAWK Financial Dashboard - Desktop Application Launcher
This file wraps the Django app in a PyWebView window for desktop use
"""

import webview
import threading
import sys
import os
import time
from django.core.management import execute_from_command_line


def start_django_server():
    """Start Django development server in background thread"""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hawk_financial.settings')
    
    # Start Django server without reload to avoid issues
    try:
        execute_from_command_line(['manage.py', 'runserver', '--noreload', '127.0.0.1:8000'])
    except KeyboardInterrupt:
        pass


def check_server_ready(url, max_attempts=30):
    """Check if Django server is ready"""
    import urllib.request
    import urllib.error
    
    for i in range(max_attempts):
        try:
            urllib.request.urlopen(url, timeout=1)
            return True
        except (urllib.error.URLError, Exception):
            time.sleep(0.5)
    return False


def main():
    """Main function to launch desktop app"""
    # Start Django server in background thread
    server_thread = threading.Thread(target=start_django_server, daemon=True)
    server_thread.start()
    
    # Wait for server to be ready
    print("Starting HAWK Financial Dashboard...")
    if not check_server_ready('http://127.0.0.1:8000'):
        print("Error: Django server failed to start")
        sys.exit(1)
    
    print("Server ready! Opening desktop window...")
    
    # Create and start PyWebView window
    window = webview.create_window(
        title='HAWK Financial Dashboard',
        url='http://127.0.0.1:8000',
        width=1400,
        height=900,
        resizable=True,
        fullscreen=False,
        min_size=(1200, 700),
    )
    
    # Start the webview
    webview.start(debug=False)


if __name__ == '__main__':
    main()