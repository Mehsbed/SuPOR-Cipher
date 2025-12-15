import os
import json
import customtkinter as ctk
from tkinter import filedialog, messagebox
from cipher_engine import SuPORCipher


DARK_BG = "#0d1117"
NEON = "#00ff41"
GLASS_BG = "#0f1624"
GLASS_ALPHA = 0.7


class GlassFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(
            master,
            corner_radius=6,
            fg_color=self._blend(GLASS_BG, GLASS_ALPHA),
            border_color=NEON,
            border_width=1,
            **kwargs,
        )

    @staticmethod
    def _blend(hex_color: str, alpha: float) -> str:
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (1, 3, 5))
        blended = tuple(int(alpha * c + (1 - alpha) * 0) for c in rgb)
        return f"#{blended[0]:02x}{blended[1]:02x}{blended[2]:02x}"


class SuPORApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("SuPOR Cipher Suite")
        self.geometry("960x640")
        self.configure(fg_color=DARK_BG)
        self.resizable(False, False)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        self.cipher = SuPORCipher()
        self.current_frame = None

        self._build_menu()
        self._build_encrypt_view()
        self._build_decrypt_view()
        self.show_frame(self.menu_frame)

    # UI Builders
    def _build_menu(self):
        self.menu_frame = GlassFrame(self)
        self.menu_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.7, relheight=0.7)

        title = ctk.CTkLabel(
            self.menu_frame,
            text="SuPOR CIPHER SUITE",
            font=("Consolas", 32, "bold"),
            text_color=NEON,
        )
        title.pack(pady=40)

        btn_encrypt = ctk.CTkButton(
            self.menu_frame,
            text="ENCRYPT FILE",
            command=lambda: self.show_frame(self.encrypt_frame),
            fg_color="transparent",
            hover_color=NEON,
            border_color=NEON,
            border_width=2,
            text_color=NEON,
            font=("Consolas", 22, "bold"),
            height=60,
        )
        btn_encrypt.pack(pady=20, ipady=10, ipadx=20, fill="x", padx=80)

        btn_decrypt = ctk.CTkButton(
            self.menu_frame,
            text="DECRYPT FILE",
            command=lambda: self.show_frame(self.decrypt_frame),
            fg_color="transparent",
            hover_color=NEON,
            border_color=NEON,
            border_width=2,
            text_color=NEON,
            font=("Consolas", 22, "bold"),
            height=60,
        )
        btn_decrypt.pack(pady=10, ipady=10, ipadx=20, fill="x", padx=80)

    def _build_encrypt_view(self):
        self.encrypt_frame = GlassFrame(self)
        self.encrypt_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.7, relheight=0.7)
        self.encrypt_frame.place_forget()

        self.enc_file_path = ctk.StringVar()

        title = ctk.CTkLabel(self.encrypt_frame, text="Encrypt a File", font=("Consolas", 26, "bold"), text_color=NEON)
        title.pack(pady=20)

        file_label = ctk.CTkLabel(self.encrypt_frame, textvariable=self.enc_file_path, font=("Consolas", 14), text_color=NEON)
        file_label.pack(pady=10)

        select_btn = ctk.CTkButton(
            self.encrypt_frame,
            text="Select File",
            command=self._select_encrypt_file,
            fg_color="transparent",
            hover_color=NEON,
            border_color=NEON,
            border_width=2,
            text_color=NEON,
            font=("Consolas", 18, "bold"),
            height=40,
        )
        select_btn.pack(pady=10, padx=40, fill="x")

        save_btn = ctk.CTkButton(
            self.encrypt_frame,
            text="Encrypt & Save",
            command=self._encrypt_and_save,
            fg_color=NEON,
            hover_color="#00cc33",
            text_color="black",
            font=("Consolas", 18, "bold"),
            height=50,
        )
        save_btn.pack(pady=30, padx=60, fill="x")

        back_btn = ctk.CTkButton(
            self.encrypt_frame,
            text="Back to Menu",
            command=lambda: self.show_frame(self.menu_frame),
            fg_color="transparent",
            hover_color=NEON,
            border_color=NEON,
            border_width=2,
            text_color=NEON,
            font=("Consolas", 14),
            height=40,
        )
        back_btn.pack(pady=10)

    def _build_decrypt_view(self):
        self.decrypt_frame = GlassFrame(self)
        self.decrypt_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.7, relheight=0.7)
        self.decrypt_frame.place_forget()

        self.dec_file_path = ctk.StringVar()
        self.dec_key_path = ctk.StringVar()

        title = ctk.CTkLabel(self.decrypt_frame, text="Decrypt a File", font=("Consolas", 26, "bold"), text_color=NEON)
        title.pack(pady=20)

        file_label = ctk.CTkLabel(self.decrypt_frame, textvariable=self.dec_file_path, font=("Consolas", 14), text_color=NEON)
        file_label.pack(pady=8)

        file_btn = ctk.CTkButton(
            self.decrypt_frame,
            text="Select Encrypted File",
            command=self._select_decrypt_file,
            fg_color="transparent",
            hover_color=NEON,
            border_color=NEON,
            border_width=2,
            text_color=NEON,
            font=("Consolas", 18, "bold"),
            height=40,
        )
        file_btn.pack(pady=10, padx=40, fill="x")

        key_label = ctk.CTkLabel(self.decrypt_frame, textvariable=self.dec_key_path, font=("Consolas", 14), text_color=NEON)
        key_label.pack(pady=8)

        key_btn = ctk.CTkButton(
            self.decrypt_frame,
            text="Select Key File",
            command=self._select_key_file,
            fg_color="transparent",
            hover_color=NEON,
            border_color=NEON,
            border_width=2,
            text_color=NEON,
            font=("Consolas", 18, "bold"),
            height=40,
        )
        key_btn.pack(pady=10, padx=40, fill="x")

        decrypt_btn = ctk.CTkButton(
            self.decrypt_frame,
            text="Decrypt & Save",
            command=self._decrypt_and_save,
            fg_color=NEON,
            hover_color="#00cc33",
            text_color="black",
            font=("Consolas", 18, "bold"),
            height=50,
        )
        decrypt_btn.pack(pady=30, padx=60, fill="x")

        back_btn = ctk.CTkButton(
            self.decrypt_frame,
            text="Back to Menu",
            command=lambda: self.show_frame(self.menu_frame),
            fg_color="transparent",
            hover_color=NEON,
            border_color=NEON,
            border_width=2,
            text_color=NEON,
            font=("Consolas", 14),
            height=40,
        )
        back_btn.pack(pady=10)

    # Navigation
    def show_frame(self, frame):
        if self.current_frame:
            self.current_frame.place_forget()
        self.current_frame = frame
        frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.7, relheight=0.7)
        self._fade_in()

    def _fade_in(self, step=0):
        if step > 10:
            return
        alpha = 0.8 + (step * 0.02)
        self.attributes("-alpha", alpha)
        self.after(15, lambda: self._fade_in(step + 1))

    # Encryption handlers
    def _select_encrypt_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[
                ("Supported Files", "*.txt;*.png;*.jpg;*.jpeg;*.pdf;*.docx"),
                ("All Files", "*.*"),
            ]
        )
        if file_path:
            self.enc_file_path.set(file_path)
            self._toast("Successfully Uploaded")

    def _encrypt_and_save(self):
        src = self.enc_file_path.get()
        if not src or not os.path.isfile(src):
            messagebox.showerror("Error", "Please select a valid file to encrypt.")
            return

        save_path = filedialog.asksaveasfilename(defaultextension=".supor", filetypes=[("SuPOR Encrypted", "*.supor"), ("All Files", "*.*")])
        if not save_path:
            return

        try:
            with open(src, "rb") as f:
                data = f.read()
            ciphertext, key = self.cipher.encrypt_bytes(data)
            with open(save_path, "wb") as out:
                out.write(ciphertext)

            key_path = save_path + ".key"
            with open(key_path, "w", encoding="utf-8") as kf:
                json.dump({"key_hex": hex(key)}, kf)

            self._toast(f"Encryption Successful\nKey saved: {key_path}")
        except Exception as exc:
            messagebox.showerror("Encryption Failed", str(exc))

    # Decryption handlers
    def _select_decrypt_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("SuPOR Encrypted", "*.supor;*.bin;*.*"), ("All Files", "*.*")]
        )
        if file_path:
            self.dec_file_path.set(file_path)

    def _select_key_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Key Files", "*.key;*.json;*.*")])
        if file_path:
            self.dec_key_path.set(file_path)

    def _decrypt_and_save(self):
        enc_path = self.dec_file_path.get()
        key_path = self.dec_key_path.get()
        if not enc_path or not os.path.isfile(enc_path):
            messagebox.showerror("Error", "Please select a valid encrypted file.")
            return
        if not key_path or not os.path.isfile(key_path):
            messagebox.showerror("Error", "Please select the key file.")
            return

        try:
            with open(key_path, "r", encoding="utf-8") as kf:
                key_data = json.load(kf)
            key_hex = key_data.get("key_hex")
            if key_hex is None:
                raise ValueError("Invalid key file.")
            key = int(key_hex, 16)
        except Exception as exc:
            messagebox.showerror("Error", f"Could not read key file: {exc}")
            return

        save_path = filedialog.asksaveasfilename(defaultextension=".restored", filetypes=[("All Files", "*.*")])
        if not save_path:
            return

        try:
            with open(enc_path, "rb") as f:
                ciphertext = f.read()
            plaintext = self.cipher.decrypt_bytes(ciphertext, key)
            with open(save_path, "wb") as out:
                out.write(plaintext)
            self._toast("Decryption Successful")
        except Exception as exc:
            messagebox.showerror("Decryption Failed", str(exc))

    # Toast notification
    def _toast(self, message: str):
        toast = ctk.CTkToplevel(self)
        toast.configure(fg_color=GLASS_BG)
        toast.overrideredirect(True)
        toast.attributes("-topmost", True)
        x = self.winfo_rootx() + self.winfo_width() // 2 - 150
        y = self.winfo_rooty() + 40
        toast.geometry(f"300x80+{x}+{y}")
        lbl = ctk.CTkLabel(toast, text=message, font=("Consolas", 14), text_color=NEON)
        lbl.pack(expand=True, fill="both", padx=10, pady=10)
        toast.after(1800, toast.destroy)


def run_app():
    app = SuPORApp()
    app.mainloop()

