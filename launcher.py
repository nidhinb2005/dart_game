#!/usr/bin/env python3
"""
Dart Game Launcher
Simple menu-driven launcher for the Dart Game
"""

import os
import sys
import subprocess
import webbrowser
from pathlib import Path

def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def show_menu():
    """Display main menu"""
    print("=" * 40)
    print("  DART GAME LAUNCHER")
    print("=" * 40)
    print()
    print("1. Generate CSV Background Gradients")
    print("2. Open Game in Browser")
    print("3. Start Web Server (localhost:8000)")
    print("4. View README")
    print("5. Exit")
    print()

def generate_cssbackgrounds():
    """Run the background generator"""
    print("\n🎨 Generating backgrounds...")
    subprocess.run([sys.executable, "generate_backgrounds.py"])
    input("\nPress Enter to continue...")

def open_game():
    """Open the game in default browser"""
    print("\n🎮 Opening Dart Game in browser...")
    game_file = Path("dart_game.html").absolute()
    webbrowser.open(f"file:///{game_file}")
    print(f"✅ Game opened! {game_file}")
    print("Close this window or press Ctrl+C to exit.")

def start_server():
    """Start a simple HTTP server"""
    print("\n🌐 Starting web server...")
    print("Open your browser to: http://localhost:8000/dart_game.html")
    print("Press Ctrl+C to stop the server\n")
    try:
        subprocess.run([sys.executable, "-m", "http.server", "8000"])
    except KeyboardInterrupt:
        print("\n✅ Server stopped.")

def view_readme():
    """Display README content"""
    try:
        with open("README.md", "r") as f:
            print("\n" + f.read())
        input("\nPress Enter to continue...")
    except FileNotFoundError:
        print("\n❌ README.md not found!")
        input("Press Enter to continue...")

def main():
    """Main launcher loop"""
    while True:
        clear_screen()
        show_menu()
        
        try:
            choice = input("Choose option (1-5): ").strip()
            
            if choice == "1":
                generate_cssbackgrounds()
            elif choice == "2":
                open_game()
                break
            elif choice == "3":
                start_server()
                break
            elif choice == "4":
                clear_screen()
                view_readme()
            elif choice == "5":
                print("\n👋 Goodbye!")
                sys.exit(0)
            else:
                input("\n❌ Invalid choice. Press Enter to try again...")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ Error: {e}")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()
