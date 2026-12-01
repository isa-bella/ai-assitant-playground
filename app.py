"""A simple AI Assistant desktop app (interface only).

Run with:  python app.py
There is no real AI yet - replies are placeholder text.
"""

import tkinter as tk
from tkinter import ttk

# ---- Colors and fonts ----------------------------------------------------
BG = "#f5f6f8"
HEADER_BG = "#2f3e55"
USER_BUBBLE = "#dbe8ff"
ASSISTANT_BUBBLE = "#eceef1"
FONT = ("Segoe UI", 11)
FONT_BOLD = ("Segoe UI", 11, "bold")

# Quick-action buttons: label -> starting prompt put in the message box
QUICK_ACTIONS = {
    "Summarize": "Summarize the following text: ",
    "Translate": "Translate this into English: ",
    "Explain": "Explain this in simple terms: ",
    "Write email": "Write a short, friendly email about: ",
    "Brainstorm": "Give me 5 ideas for: ",
}


class AssistantApp:
    def __init__(self, root):
        self.root = root
        root.title("AI Assistant")
        root.geometry("800x600")
        root.minsize(500, 400)
        root.configure(bg=BG)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton", font=("Segoe UI", 10), padding=(10, 5))
        style.configure("Send.TButton", font=FONT_BOLD, padding=(16, 8))

        self.build_header()
        self.build_quick_actions()
        self.build_chat_area()
        self.build_input_area()

        self.add_message("assistant", "Hi! I'm your AI assistant. How can I help you today?")
        self.input_box.focus_set()

    # ---- Header ----------------------------------------------------------
    def build_header(self):
        header = tk.Frame(self.root, bg=HEADER_BG, padx=16, pady=10)
        header.pack(fill="x")
        tk.Label(header, text="AI Assistant", bg=HEADER_BG, fg="white",
                 font=("Segoe UI", 16, "bold")).pack(anchor="w")
        tk.Label(header, text="Your helpful desktop companion (demo mode)",
                 bg=HEADER_BG, fg="#c9d3e3", font=("Segoe UI", 10)).pack(anchor="w")

    # ---- Quick-action buttons ---------------------------------------------
    def build_quick_actions(self):
        bar = tk.Frame(self.root, bg=BG, padx=12, pady=8)
        bar.pack(fill="x")
        for label, prompt in QUICK_ACTIONS.items():
            ttk.Button(bar, text=label,
                       command=lambda p=prompt: self.use_quick_action(p)
                       ).pack(side="left", padx=4)

    def use_quick_action(self, prompt):
        self.input_box.delete("1.0", "end")
        self.input_box.insert("1.0", prompt)
        self.input_box.focus_set()
        self.input_box.mark_set("insert", "end")

    # ---- Chat area ----------------------------------------------------------
    def build_chat_area(self):
        frame = tk.Frame(self.root, bg=BG, padx=16)
        frame.pack(fill="both", expand=True)

        self.chat = tk.Text(frame, wrap="word", font=FONT, bg="white",
                            relief="flat", padx=12, pady=12, state="disabled",
                            spacing1=4, spacing3=4)
        scrollbar = ttk.Scrollbar(frame, command=self.chat.yview)
        self.chat.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.chat.pack(side="left", fill="both", expand=True)

        # Text tags give each kind of message its own look
        self.chat.tag_configure("user_name", font=FONT_BOLD, justify="right",
                                foreground="#2b5cb8")
        self.chat.tag_configure("user", justify="right", background=USER_BUBBLE,
                                lmargin1=120, lmargin2=120, rmargin=8)
        self.chat.tag_configure("assistant_name", font=FONT_BOLD,
                                foreground="#3d4b5f")
        self.chat.tag_configure("assistant", background=ASSISTANT_BUBBLE,
                                lmargin1=8, lmargin2=8, rmargin=120)
        self.chat.tag_configure("typing", foreground="#888888",
                                font=("Segoe UI", 10, "italic"))

    def add_message(self, sender, text):
        """Add a message to the chat. sender is 'user' or 'assistant'."""
        name = "You" if sender == "user" else "Assistant"
        self.chat.configure(state="normal")
        self.chat.insert("end", name + "\n", sender + "_name")
        self.chat.insert("end", text + "\n", sender)
        self.chat.insert("end", "\n")
        self.chat.configure(state="disabled")
        self.chat.see("end")

    # ---- Message box and Send button -------------------------------------
    def build_input_area(self):
        frame = tk.Frame(self.root, bg=BG, padx=16, pady=12)
        frame.pack(fill="x")

        self.input_box = tk.Text(frame, height=3, wrap="word", font=FONT,
                                 relief="solid", borderwidth=1, padx=8, pady=6)
        self.input_box.pack(side="left", fill="x", expand=True)
        self.input_box.bind("<Return>", self.on_enter)

        ttk.Button(frame, text="Send", style="Send.TButton",
                   command=self.send_message).pack(side="left", padx=(10, 0))

    def on_enter(self, event):
        if event.state & 0x0001:  # Shift is held: allow a new line
            return None
        self.send_message()
        return "break"  # stop Tkinter from adding a new line

    def send_message(self):
        text = self.input_box.get("1.0", "end").strip()
        if not text:
            return
        self.input_box.delete("1.0", "end")
        self.add_message("user", text)
        self.show_typing()
        self.root.after(600, lambda: self.reply(text))

    # ---- Placeholder reply (no real AI yet) -----------------------------------
    def show_typing(self):
        self.chat.configure(state="normal")
        self.chat.insert("end", "Assistant is typing...\n", "typing")
        self.chat.configure(state="disabled")
        self.chat.see("end")

    def reply(self, user_text):
        # Remove the "typing" line, then add the demo reply
        ranges = self.chat.tag_ranges("typing")
        if ranges:
            self.chat.configure(state="normal")
            self.chat.delete(ranges[0], ranges[-1])
            self.chat.configure(state="disabled")
        self.add_message("assistant",
                         f"(Demo) You said: \"{user_text}\". "
                         "AI is not connected yet.")


if __name__ == "__main__":
    root = tk.Tk()
    AssistantApp(root)
    root.mainloop()
