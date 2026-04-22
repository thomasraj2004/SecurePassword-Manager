"""
main.py - Entry point for the PassVault Password Manager.

Run with:
    python main.py

This file:
  1. Initialises the SQLite database (creates tables if needed).
  2. Creates the main Tkinter window.
  3. Shows the AuthScreen (login/register).
  4. After login, transitions to the DashboardScreen.
"""

import tkinter as tk
import db
from gui import AuthScreen, DashboardScreen


class App(tk.Tk):
    """
    Root application window.
    Manages screen transitions (Auth ↔ Dashboard).
    """

    def __init__(self):
        super().__init__()
        self.title("PassVault – Secure Password Manager")
        self.geometry("520x600")
        self.minsize(480, 520)
        self.configure(bg="#0f0f1a")

        # Centre window on screen
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        w, h = 520, 600
        self.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")

        self._current_screen = None
        self._show_auth()

    def _clear_screen(self):
        """Remove the currently displayed screen frame."""
        if self._current_screen:
            self._current_screen.destroy()
            self._current_screen = None

    def _show_auth(self):
        """Display the Login/Register screen."""
        self._clear_screen()
        self.geometry("520x600")
        screen = AuthScreen(self, on_login_success=self._on_login)
        screen.pack(fill="both", expand=True)
        self._current_screen = screen

    def _on_login(self, user_id: int, username: str):
        """Called by AuthScreen after a successful login."""
        self._clear_screen()
        self.geometry("620x500")
        screen = DashboardScreen(
            self,
            user_id=user_id,
            username=username,
            on_logout=self._show_auth
        )
        screen.pack(fill="both", expand=True)
        self._current_screen = screen


def main():
    # Step 1: Set up the database (creates .db file and tables if they don't exist)
    db.initialize_database()

    # Step 2: Launch the GUI application
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
