"""
gui.py - All GUI screens for the Password Manager application.
Built with Tkinter. Screens:
  1. AuthScreen  - Login / Register
  2. DashboardScreen - Main menu after login
  3. AddPasswordScreen - Add new password entry
  4. ViewPasswordsScreen - Browse, search, view and delete saved passwords
"""

import tkinter as tk
from tkinter import ttk, messagebox
import auth
import db
import crypto
import utils

# ─── Design Constants ─────────────────────────────────────────────────────────
BG_DARK      = "#0f0f1a"
BG_CARD      = "#1a1a2e"
BG_INPUT     = "#16213e"
ACCENT       = "#7c3aed"        # Purple
ACCENT_HOVER = "#6d28d9"
SUCCESS      = "#10b981"
DANGER       = "#ef4444"
TEXT_PRIMARY = "#f1f5f9"
TEXT_MUTED   = "#94a3b8"
BORDER       = "#334155"
FONT_TITLE   = ("Helvetica", 24, "bold")
FONT_HEADING = ("Helvetica", 14, "bold")
FONT_BODY    = ("Helvetica", 11)
FONT_SMALL   = ("Helvetica", 9)


def _styled_button(parent, text, command, color=ACCENT, width=20):
    """Helper: create a flat coloured button with hover effect."""
    btn = tk.Button(
        parent, text=text, command=command,
        bg=color, fg=TEXT_PRIMARY, font=("Helvetica", 11, "bold"),
        relief="flat", cursor="hand2", width=width,
        pady=8, activebackground=ACCENT_HOVER, activeforeground=TEXT_PRIMARY,
        bd=0
    )
    return btn


def _entry(parent, show=None, width=35):
    """Helper: create a styled Entry widget."""
    e = tk.Entry(
        parent, bg=BG_INPUT, fg=TEXT_PRIMARY, font=FONT_BODY,
        relief="flat", insertbackground=TEXT_PRIMARY,
        highlightthickness=1, highlightcolor=ACCENT,
        highlightbackground=BORDER, show=show, width=width
    )
    return e


def _label(parent, text, font=FONT_BODY, fg=TEXT_PRIMARY, anchor="w"):
    return tk.Label(parent, text=text, bg=BG_CARD, fg=fg, font=font, anchor=anchor)


# ─── Auth Screen ──────────────────────────────────────────────────────────────

class AuthScreen(tk.Frame):
    """
    Login and Register screen.
    Tabs let the user switch between logging in and creating a new account.
    """

    def __init__(self, master, on_login_success):
        super().__init__(master, bg=BG_DARK)
        self.master = master
        self.on_login_success = on_login_success  # Callback: (user_id, username) -> None
        self._build_ui()

    def _build_ui(self):
        # Outer container centred in window
        outer = tk.Frame(self, bg=BG_DARK)
        outer.place(relx=0.5, rely=0.5, anchor="center")

        # Title
        tk.Label(outer, text="🔐 PassVault", bg=BG_DARK,
                 fg=ACCENT, font=("Helvetica", 30, "bold")).pack(pady=(0, 4))
        tk.Label(outer, text="Secure Password Manager",
                 bg=BG_DARK, fg=TEXT_MUTED, font=FONT_BODY).pack(pady=(0, 24))

        # Card frame
        card = tk.Frame(outer, bg=BG_CARD, padx=36, pady=32)
        card.pack()

        # Tab buttons (Login / Register)
        tab_row = tk.Frame(card, bg=BG_CARD)
        tab_row.pack(fill="x", pady=(0, 20))

        self._tab_var = tk.StringVar(value="login")
        self._login_tab_btn = tk.Button(
            tab_row, text="Login", bg=ACCENT, fg=TEXT_PRIMARY,
            font=("Helvetica", 11, "bold"), relief="flat", cursor="hand2",
            width=12, pady=6, command=self._show_login,
            activebackground=ACCENT_HOVER, activeforeground=TEXT_PRIMARY
        )
        self._login_tab_btn.pack(side="left", padx=(0, 4))

        self._reg_tab_btn = tk.Button(
            tab_row, text="Register", bg=BG_INPUT, fg=TEXT_MUTED,
            font=("Helvetica", 11), relief="flat", cursor="hand2",
            width=12, pady=6, command=self._show_register,
            activebackground=BG_INPUT, activeforeground=TEXT_PRIMARY
        )
        self._reg_tab_btn.pack(side="left")

        # Shared content area
        self._content = tk.Frame(card, bg=BG_CARD)
        self._content.pack(fill="both")

        self._show_login()

    def _clear_content(self):
        for w in self._content.winfo_children():
            w.destroy()

    def _show_login(self):
        self._clear_content()
        self._login_tab_btn.config(bg=ACCENT, fg=TEXT_PRIMARY)
        self._reg_tab_btn.config(bg=BG_INPUT, fg=TEXT_MUTED)

        f = self._content
        _label(f, "Username").pack(anchor="w", pady=(0, 4))
        self._login_user = _entry(f)
        self._login_user.pack(pady=(0, 12), ipady=6)

        _label(f, "Password").pack(anchor="w", pady=(0, 4))
        self._login_pass = _entry(f, show="•")
        self._login_pass.pack(pady=(0, 20), ipady=6)

        _styled_button(f, "Login →", self._do_login, width=35).pack(pady=(0, 4))
        self._login_user.focus()
        # Allow pressing Enter to login
        self._login_pass.bind("<Return>", lambda e: self._do_login())

    def _show_register(self):
        self._clear_content()
        self._login_tab_btn.config(bg=BG_INPUT, fg=TEXT_MUTED)
        self._reg_tab_btn.config(bg=ACCENT, fg=TEXT_PRIMARY)

        f = self._content
        _label(f, "Username").pack(anchor="w", pady=(0, 4))
        self._reg_user = _entry(f)
        self._reg_user.pack(pady=(0, 12), ipady=6)

        _label(f, "Password").pack(anchor="w", pady=(0, 4))
        self._reg_pass = _entry(f, show="•")
        self._reg_pass.pack(pady=(0, 12), ipady=6)

        _label(f, "Confirm Password").pack(anchor="w", pady=(0, 4))
        self._reg_confirm = _entry(f, show="•")
        self._reg_confirm.pack(pady=(0, 20), ipady=6)

        _styled_button(f, "Create Account", self._do_register, width=35).pack()
        self._reg_user.focus()
        self._reg_confirm.bind("<Return>", lambda e: self._do_register())

    def _do_login(self):
        username = self._login_user.get()
        password = self._login_pass.get()
        ok, msg, user_id = auth.login_user(username, password)
        if ok:
            self.on_login_success(user_id, username)
        else:
            messagebox.showerror("Login Failed", msg)

    def _do_register(self):
        username  = self._reg_user.get()
        password  = self._reg_pass.get()
        confirm   = self._reg_confirm.get()
        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match.")
            return
        ok, msg = auth.register_user(username, password)
        if ok:
            messagebox.showinfo("Success", msg)
            self._show_login()
        else:
            messagebox.showerror("Registration Failed", msg)


# ─── Dashboard Screen ─────────────────────────────────────────────────────────

class DashboardScreen(tk.Frame):
    """
    Main menu shown after a successful login.
    Provides navigation buttons to all features.
    """

    def __init__(self, master, user_id: int, username: str, on_logout):
        super().__init__(master, bg=BG_DARK)
        self.user_id  = user_id
        self.username = username
        self.on_logout = on_logout
        self._build_ui()

    def _build_ui(self):
        # Header bar
        header = tk.Frame(self, bg=BG_CARD, pady=16)
        header.pack(fill="x")
        tk.Label(header, text="🔐 PassVault", bg=BG_CARD,
                 fg=ACCENT, font=("Helvetica", 20, "bold")).pack(side="left", padx=24)
        tk.Label(header, text=f"Logged in as  {self.username}",
                 bg=BG_CARD, fg=TEXT_MUTED, font=FONT_SMALL).pack(side="left")
        _styled_button(header, "Logout", self.on_logout, color="#334155", width=10).pack(side="right", padx=24)

        # Main content area
        center = tk.Frame(self, bg=BG_DARK)
        center.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(center, text="What would you like to do?",
                 bg=BG_DARK, fg=TEXT_PRIMARY, font=FONT_HEADING).pack(pady=(0, 32))

        btn_data = [
            ("➕  Add New Password",    self._open_add,    ACCENT),
            ("🔑  View All Passwords",  self._open_view,   "#0f766e"),
            ("🔍  Search Passwords",    self._open_search, "#1e40af"),
        ]

        for label, cmd, color in btn_data:
            _styled_button(center, label, cmd, color=color, width=32).pack(pady=8, ipady=6)

    def _open_add(self):
        AddPasswordScreen(self.master, self.user_id)

    def _open_view(self):
        ViewPasswordsScreen(self.master, self.user_id, search_mode=False)

    def _open_search(self):
        ViewPasswordsScreen(self.master, self.user_id, search_mode=True)


# ─── Add Password Screen ──────────────────────────────────────────────────────

class AddPasswordScreen(tk.Toplevel):
    """
    Modal window for adding a new password entry.
    Includes a password generator button.
    """

    def __init__(self, master, user_id: int):
        super().__init__(master)
        self.user_id = user_id
        self.title("Add New Password")
        self.resizable(False, False)
        self.configure(bg=BG_DARK)
        self.grab_set()  # Make modal
        self._build_ui()
        self._center()

    def _center(self):
        self.update_idletasks()
        w, h = self.winfo_width(), self.winfo_height()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"+{(sw-w)//2}+{(sh-h)//2}")

    def _build_ui(self):
        card = tk.Frame(self, bg=BG_CARD, padx=32, pady=28)
        card.pack(padx=20, pady=20)

        tk.Label(card, text="➕ Add New Password", bg=BG_CARD,
                 fg=ACCENT, font=FONT_HEADING).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        fields = [("Website / App", False), ("Username / Email", False), ("Password", True)]
        self._entries = {}

        for i, (label, secret) in enumerate(fields, start=1):
            tk.Label(card, text=label, bg=BG_CARD, fg=TEXT_MUTED,
                     font=FONT_SMALL).grid(row=i*2-1, column=0, sticky="w", pady=(0, 2))
            e = _entry(card, show="•" if secret else None, width=36)
            e.grid(row=i*2, column=0, pady=(0, 14), ipady=6, padx=(0, 8))
            self._entries[label] = e

            if secret:
                # Eye toggle for password visibility
                self._show_pass = tk.BooleanVar(value=False)
                toggle = tk.Checkbutton(
                    card, text="👁", variable=self._show_pass,
                    command=lambda: e.config(show="" if self._show_pass.get() else "•"),
                    bg=BG_CARD, fg=TEXT_MUTED, font=FONT_SMALL,
                    activebackground=BG_CARD, selectcolor=BG_INPUT, relief="flat", cursor="hand2"
                )
                toggle.grid(row=i*2, column=1, sticky="w")

        # Password generator
        gen_frame = tk.Frame(card, bg=BG_CARD)
        gen_frame.grid(row=99, column=0, columnspan=2, pady=(0, 16), sticky="w")
        tk.Label(gen_frame, text="Generate:", bg=BG_CARD, fg=TEXT_MUTED, font=FONT_SMALL).pack(side="left")
        tk.Label(gen_frame, text="Length:", bg=BG_CARD, fg=TEXT_MUTED, font=FONT_SMALL).pack(side="left", padx=(12, 4))
        self._gen_len = tk.Spinbox(gen_frame, from_=8, to=64, width=4,
                                   bg=BG_INPUT, fg=TEXT_PRIMARY, buttonbackground=BG_INPUT,
                                   relief="flat", font=FONT_SMALL)
        self._gen_len.delete(0, "end")
        self._gen_len.insert(0, "16")
        self._gen_len.pack(side="left", padx=(0, 8))
        _styled_button(gen_frame, "⚡ Generate", self._generate_password, width=14).pack(side="left")

        # Save button
        _styled_button(card, "💾  Save Password", self._save, color=SUCCESS, width=38).grid(
            row=100, column=0, columnspan=2, pady=(4, 0), ipady=6)

    def _generate_password(self):
        try:
            length = int(self._gen_len.get())
        except ValueError:
            length = 16
        pwd = utils.generate_password(length=length)
        pass_entry = self._entries["Password"]
        pass_entry.delete(0, "end")
        pass_entry.insert(0, pwd)
        pass_entry.config(show="")  # Show it so user can see what was generated

    def _save(self):
        website  = self._entries["Website / App"].get().strip()
        username = self._entries["Username / Email"].get().strip()
        password = self._entries["Password"].get()

        if not website or not username or not password:
            messagebox.showerror("Missing Fields", "All fields are required.", parent=self)
            return

        try:
            encrypted = crypto.encrypt_password(password)
            db.add_password(self.user_id, website, username, encrypted)
            messagebox.showinfo("Saved", f"Password for '{website}' saved successfully!", parent=self)
            self.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save: {e}", parent=self)


# ─── View Passwords Screen ────────────────────────────────────────────────────

class ViewPasswordsScreen(tk.Toplevel):
    """
    Window for viewing, searching, and deleting saved password entries.
    Clicking 'View' on a row decrypts and shows the password in a popup.
    """

    def __init__(self, master, user_id: int, search_mode: bool = False):
        super().__init__(master)
        self.user_id     = user_id
        self.search_mode = search_mode
        self.title("🔍 Search Passwords" if search_mode else "🔑 Saved Passwords")
        self.geometry("760x520")
        self.configure(bg=BG_DARK)
        self._build_ui()
        self._center()
        if not search_mode:
            self._load_passwords()

    def _center(self):
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        w, h = 760, 520
        self.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")

    def _build_ui(self):
        # Top bar
        top = tk.Frame(self, bg=BG_CARD, pady=12, padx=16)
        top.pack(fill="x")

        title_text = "🔍 Search Passwords" if self.search_mode else "🔑 All Saved Passwords"
        tk.Label(top, text=title_text, bg=BG_CARD, fg=ACCENT, font=FONT_HEADING).pack(side="left")

        # Search bar (always visible but prominent in search_mode)
        search_frame = tk.Frame(top, bg=BG_CARD)
        search_frame.pack(side="right")
        tk.Label(search_frame, text="Search:", bg=BG_CARD, fg=TEXT_MUTED, font=FONT_SMALL).pack(side="left", padx=(0, 6))
        self._search_var = tk.StringVar()
        se = _entry(search_frame, width=22)
        se.config(textvariable=self._search_var)
        se.pack(side="left", ipady=5, padx=(0, 8))
        _styled_button(search_frame, "Search", self._do_search, width=8).pack(side="left", padx=(0, 4))
        _styled_button(search_frame, "All", self._load_passwords, color="#334155", width=5).pack(side="left")
        se.bind("<Return>", lambda e: self._do_search())

        if self.search_mode:
            se.focus()

        # Treeview table
        tree_frame = tk.Frame(self, bg=BG_DARK)
        tree_frame.pack(fill="both", expand=True, padx=16, pady=12)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Custom.Treeview",
                        background=BG_CARD, foreground=TEXT_PRIMARY,
                        fieldbackground=BG_CARD, rowheight=32,
                        font=FONT_BODY)
        style.configure("Custom.Treeview.Heading",
                        background=BG_INPUT, foreground=ACCENT,
                        font=("Helvetica", 10, "bold"), relief="flat")
        style.map("Custom.Treeview", background=[("selected", ACCENT)])

        cols = ("ID", "Website", "Username", "Password", "Actions")
        self._tree = ttk.Treeview(tree_frame, columns=cols, show="headings",
                                  style="Custom.Treeview", selectmode="browse")

        widths = {"ID": 40, "Website": 160, "Username": 180, "Password": 180, "Actions": 120}
        for col in cols:
            self._tree.heading(col, text=col)
            self._tree.column(col, width=widths[col], anchor="center" if col in ("ID", "Actions") else "w")

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self._tree.yview)
        self._tree.configure(yscrollcommand=scrollbar.set)
        self._tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Bind click for action buttons simulation
        self._tree.bind("<ButtonRelease-1>", self._on_tree_click)

        # Status bar
        self._status = tk.Label(self, text="", bg=BG_DARK, fg=TEXT_MUTED, font=FONT_SMALL)
        self._status.pack(pady=(0, 8))

    def _load_passwords(self, event=None):
        rows = db.get_all_passwords(self.user_id)
        self._populate_tree(rows)

    def _do_search(self):
        keyword = self._search_var.get().strip()
        if not keyword:
            self._load_passwords()
            return
        rows = db.search_passwords(self.user_id, keyword)
        self._populate_tree(rows)

    def _populate_tree(self, rows):
        # Clear existing rows
        for item in self._tree.get_children():
            self._tree.delete(item)

        for row in rows:
            self._tree.insert("", "end", iid=str(row["id"]),
                               values=(row["id"], row["website"], row["username"],
                                       "••••••••", "View  |  Delete"))

        count = len(rows)
        self._status.config(text=f"{count} entr{'y' if count == 1 else 'ies'} found.")

    def _on_tree_click(self, event):
        """Detect clicks on the 'Actions' column and route to view/delete."""
        region = self._tree.identify("region", event.x, event.y)
        if region != "cell":
            return
        col = self._tree.identify_column(event.x)
        if col != "#5":   # Actions column
            return

        item = self._tree.identify_row(event.y)
        if not item:
            return

        # Determine sub-click: left half = View, right half = Delete
        cell_bbox = self._tree.bbox(item, "#5")
        if not cell_bbox:
            return
        midpoint = cell_bbox[0] + cell_bbox[2] // 2

        if event.x < midpoint:
            self._view_password(int(item))
        else:
            self._delete_password(int(item))

    def _view_password(self, password_id: int):
        """Decrypt and show the password for the selected entry."""
        # Find the encrypted password from DB
        rows = db.get_all_passwords(self.user_id)
        target = next((r for r in rows if r["id"] == password_id), None)
        if not target:
            messagebox.showerror("Error", "Entry not found.", parent=self)
            return
        try:
            plain = crypto.decrypt_password(target["encrypted_password"])
        except Exception as e:
            messagebox.showerror("Decryption Error", f"Could not decrypt: {e}", parent=self)
            return

        # Show in a small popup with copy button
        popup = tk.Toplevel(self)
        popup.title("Password Details")
        popup.resizable(False, False)
        popup.configure(bg=BG_CARD)
        popup.grab_set()

        f = tk.Frame(popup, bg=BG_CARD, padx=28, pady=24)
        f.pack()

        for lbl, val in [("Website", target["website"]),
                          ("Username", target["username"]),
                          ("Password", plain)]:
            tk.Label(f, text=lbl, bg=BG_CARD, fg=TEXT_MUTED, font=FONT_SMALL).pack(anchor="w")
            row_f = tk.Frame(f, bg=BG_CARD)
            row_f.pack(fill="x", pady=(0, 12))
            e = tk.Entry(row_f, bg=BG_INPUT, fg=TEXT_PRIMARY, font=FONT_BODY,
                         relief="flat", width=30, readonlybackground=BG_INPUT)
            e.insert(0, val)
            e.config(state="readonly")
            e.pack(side="left", ipady=5, padx=(0, 8))
            def _copy(v=val):
                popup.clipboard_clear()
                popup.clipboard_append(v)
                messagebox.showinfo("Copied", f"'{lbl}' copied to clipboard!", parent=popup)
            tk.Button(row_f, text="Copy", command=_copy,
                      bg=ACCENT, fg=TEXT_PRIMARY, font=FONT_SMALL,
                      relief="flat", cursor="hand2", padx=8, pady=4).pack(side="left")

        _styled_button(f, "Close", popup.destroy, color="#334155", width=20).pack(pady=(4, 0))

        # Centre popup
        popup.update_idletasks()
        sw = popup.winfo_screenwidth()
        sh = popup.winfo_screenheight()
        w, h = popup.winfo_width(), popup.winfo_height()
        popup.geometry(f"+{(sw-w)//2}+{(sh-h)//2}")

    def _delete_password(self, password_id: int):
        """Confirm and delete the selected password entry."""
        rows = db.get_all_passwords(self.user_id)
        target = next((r for r in rows if r["id"] == password_id), None)
        if not target:
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Delete the password for '{target['website']}'?\nThis cannot be undone.",
            parent=self
        )
        if not confirm:
            return

        if db.delete_password(password_id, self.user_id):
            self._tree.delete(str(password_id))
            messagebox.showinfo("Deleted", "Password entry deleted.", parent=self)
            self._load_passwords()
        else:
            messagebox.showerror("Error", "Could not delete entry.", parent=self)
