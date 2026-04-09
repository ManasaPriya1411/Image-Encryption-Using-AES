import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from PIL import Image, ImageTk

from crypto_utils import encrypt_image, decrypt_image
from otp_mail import send_otp, verify_otp
from database import register_user, login_user, get_user_email
from database import update_password

class App:


    def __init__(self, root):

        self.root = root
        self.root.title("Image Encryption System")
        self.root.geometry("900x600")
        self.root.resizable(True, True)

        bg = Image.open(r"C:\Users\Manasa\Documents\mini_project\mini_project\AES_image_encryption\background_image.jpg")
        self.bg_original = bg
        self.bg_img = ImageTk.PhotoImage(bg)

        self.bg_label = tk.Label(root, image=self.bg_img)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.image_path = None
        self.preview_label = None
        self.current_user = None
        self.bg_toggled = False  # for switching background


        self.login_screen()

# ---------- CLEAR SCREEN ----------

    def clear(self):

        for widget in self.root.winfo_children():
            widget.destroy()

        self.bg_label = tk.Label(self.root, image=self.bg_img)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    # ---------- LOGIN SCREEN ----------

    def login_screen(self):

        self.clear()

        frame = tk.Frame(self.root, bg="#0b1c2c")
        frame.place(relx=0.5, rely=0.5, anchor="center", width=380, height=380)

        # 🔒 ICON (optional)
        tk.Label(frame,
                 text="🔒",
                 font=("Arial", 26),
                 bg="#0b1c2c",
                 fg="#4aa3ff").pack(pady=(5, 2))

        # MAIN HEADING
        tk.Label(frame,
                 text="Secure Image Encryption",
                 font=("Arial", 16, "bold"),
                 fg="white",
                 bg="#0b1c2c").pack(pady=2)

        # SUBTEXT
        tk.Label(frame,
                 text="Please login to continue",
                 font=("Arial", 9),
                 fg="lightgray",
                 bg="#0b1c2c").pack(pady=(0, 8))

        tk.Label(frame, text="Username", fg="white", bg="#0b1c2c").pack()
        self.username = tk.Entry(frame)
        self.username.pack(pady=5)

        tk.Label(frame, text="Password", fg="white", bg="#0b1c2c").pack()
        self.password = tk.Entry(frame, show="*")
        self.password.pack(pady=5)

        tk.Button(frame, text="Login",
                width=15,
                bg="#1f8fff",
                fg="white",
                command=self.login).pack(pady=10)
        
        # ---------- BOTTOM OPTIONS (SIDE BY SIDE) ----------
        bottom_options = tk.Frame(frame, bg="#0b1c2c")
        bottom_options.pack(pady=10)

        # Register Button
        tk.Button(bottom_options,
                  text="Register",
                  width=12,
                  bg="#00c853",
                  fg="white",
                  command=self.register_screen).grid(row=0, column=0, padx=5)

        # Forgot Password Label
        forgot_label = tk.Label(bottom_options,
                                text="Forgot Password?",
                                fg="lightblue",
                                bg="#0b1c2c",
                                cursor="hand2",
                                font=("Arial", 10, "underline"))
        forgot_label.grid(row=0, column=1, padx=5)

        forgot_label.bind("<Button-1>", lambda e: self.forgot_password())

    # ---------- REGISTER SCREEN ----------

    def register_screen(self):

        self.clear()

        frame = tk.Frame(self.root, bg="#0b1c2c")
        frame.place(relx=0.5, rely=0.5, anchor="center", width=320, height=330)

        tk.Label(frame, text="REGISTER",
                font=("Arial", 18, "bold"),
                fg="white", bg="#0b1c2c").pack(pady=10)

        tk.Label(frame, text="Username", fg="white", bg="#0b1c2c").pack()
        self.reg_user = tk.Entry(frame)
        self.reg_user.pack(pady=5)

        tk.Label(frame, text="Password", fg="white", bg="#0b1c2c").pack()
        self.reg_pass = tk.Entry(frame, show="*")
        self.reg_pass.pack(pady=5)

        tk.Label(frame, text="Email", fg="white", bg="#0b1c2c").pack()
        self.reg_email = tk.Entry(frame)
        self.reg_email.pack(pady=5)

        tk.Button(frame, text="Register",
                width=15,
                bg="#00c853",
                fg="white",
                command=self.register).pack(pady=10)

        tk.Button(frame, text="Back",
                width=15,
                bg="#ff3d00",
                fg="white",
                command=self.login_screen).pack()

    def register(self):

        if register_user(
                self.reg_user.get(),
                self.reg_pass.get(),
                self.reg_email.get()):

            messagebox.showinfo("Success", "Registration successful")
            self.login_screen()

        else:
            messagebox.showerror("Error", "User already exists")

    # ---------- LOGIN ----------

    def login(self):

        user = self.username.get()
        pwd = self.password.get()

        if login_user(user, pwd):

            self.current_user = user
            self.user_password = pwd
            messagebox.showinfo("Success", "Login successful")
            self.main_screen()

        else:
            messagebox.showerror("Error", "Invalid login credentials")

    # ---------- FORGOT PASSWORD ----------
    def forgot_password(self):
        
        username = simpledialog.askstring("Forgot Password", "Enter your username:", parent=self.root)
        if not username:
            return

        email = get_user_email(username)

        if not email:
            messagebox.showerror("Error", "User not found")
            return

        # 🔐 Send OTP
        send_otp(email, "reset")

        messagebox.showinfo("OTP Sent", f"🔑 OTP sent to {email} for password reset")

        entered = simpledialog.askstring("OTP Verification", "Enter OTP:", parent=self.root)
        if not entered:
            return

        if not verify_otp(email, entered):
            messagebox.showerror("Error", "Invalid OTP")
            return

        new_pass = simpledialog.askstring("Reset Password", "Enter new password:", show="*", parent=self.root)
        if not new_pass:
            return

        if update_password(username, new_pass):
            messagebox.showinfo("Success", "Password reset successful! Please login again.")
        else:
            messagebox.showerror("Error", "Failed to reset password")

    # ---------- MAIN SCREEN ----------

    def main_screen(self):
        
        self.clear()

        # ---------- LEFT SIDEBAR ----------
        sidebar = tk.Frame(self.root, bg="#08121c")
        sidebar.place(x=0, y=0, width=180, relheight=1)

        #  USER INFO
        tk.Label(sidebar,
                 text=f"👤 {self.current_user}",
                 font=("Arial", 10, "bold"),
                 bg="#08121c",
                 fg="white").pack(pady=(20, 5))


        #  TOGGLE THEME
        tk.Button(sidebar,
                  text=" Toggle Theme",
                  font=("Arial", 10, "bold"),
                  bg="#2e86c1",
                  fg="white",
                  width=18,
                  command=self.toggle_theme
                  ).pack(pady=10)


        # 🎨 CHANGE BACKGROUND
        tk.Button(sidebar,
                  text="🎨 Change Background",
                  font=("Arial", 10, "bold"),
                  bg="#8e44ad",
                  fg="white",
                  width=18,
                  command=self.toggle_background
                ).pack(pady=10)

        # ---------- MAIN AREA ----------
        self.main_area = tk.Frame(self.root, bg="#0b1c2c")
        self.main_area.pack(fill="both", expand=True, padx=(180,0))

        # ---------- TITLE ----------
        tk.Label(self.main_area,
                 text="AES IMAGE ENCRYPTION",
                 font=("Arial", 26, "bold"),
                 fg="white",
                 bg="#0b1c2c").pack(pady=20)

        tk.Label(self.main_area,
                 text=f"Welcome, {self.current_user}",
                 font=("Arial", 12),
                 fg="lightgreen",
                 bg="#0b1c2c").pack()

        # ---------- CARD (CENTER BOX) ----------
        self.card = tk.Frame(self.main_area, bg="#102a43")
        self.card.place(relx=0.5, rely=0.5, anchor="center", width=450, height=450)

        tk.Label(self.card,
                 text="Secure Image",
                 font=("Arial", 18, "bold"),
                 fg="white",
                 bg="#102a43").pack(pady=(15, 5))

        # ---------- SELECT IMAGE ----------
        tk.Button(self.card,
                  text="📁 Select Image",
                  font=("Arial", 12, "bold"),
                  bg="#1f8fff",
                  fg="white",
                  width=20,
                  command=self.select_image).pack(pady=15)

        # ---------- PREVIEW ----------
        self.preview_label = tk.Label(self.card, bg="#102a43")
        self.preview_label.pack(pady=10)

        # ---------- ACTION BUTTONS ----------
        btn_frame = tk.Frame(self.card, bg="#102a43")
        btn_frame.pack(pady=15)

        tk.Button(btn_frame,
                  text="🔒 Encrypt",
                  font=("Arial", 11, "bold"),
                  bg="#00c853",
                  fg="white",
                  width=15,
                  command=self.encrypt).grid(row=0, column=0, padx=10)

        tk.Button(btn_frame,
                  text="🔓 Decrypt",
                  font=("Arial", 11, "bold"),
                  bg="#ff3d00",
                  fg="white",
                  width=15,
                  command=self.decrypt).grid(row=0, column=1, padx=10)

        # ---------- BOTTOM BUTTONS ----------
        bottom_frame = tk.Frame(self.main_area, bg="#0b1c2c")
        bottom_frame.pack(side="bottom", pady=15)

        tk.Button(bottom_frame,
                  text="Logout",
                  font=("Arial", 10, "bold"),
                  bg="#b71c1c",
                  fg="white",
                  width=15,
                  command=self.login_screen).grid(row=0, column=0, padx=10)

        tk.Button(bottom_frame,
                  text="Refresh",
                  font=("Arial", 10, "bold"),
                  bg="#2962ff",
                  fg="white",
                  width=15,
                  command=self.main_screen).grid(row=0, column=1, padx=10)

    # ---------- IMAGE PREVIEW ----------

    def select_image(self):
                        #changed from askopenfilename to askopenfilenames
        self.image_path = filedialog.askopenfilenames(
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )

        if not self.image_path:
            return
                
        try:
            
            img = Image.open(self.image_path[0])
            img = img.resize((200, 200))

            photo = ImageTk.PhotoImage(img)

            self.preview_label.config(image=photo)
            self.preview_label.image = photo
            
        except:
            # If image is encrypted (cannot open)
            self.preview_label.config(image=None)

            messagebox.showwarning(
                "Encrypted Image",
                "⚠️ This image is encrypted and cannot be previewed.\n\n"
                "Please decrypt the image first."
            )

    # ---------- ENCRYPT ----------

    def encrypt(self):
        if not self.image_path:
            messagebox.showerror("Error", "Select image first")
            return
        
        if not messagebox.askyesno("Confirm", "Do you want to encrypt this image?"):
            return
        
        #  Get email
        email = get_user_email(self.current_user)

        if not email:
            messagebox.showerror("Error", "No email found")
            return

        #  Send OTP
        send_otp(email, "encrypt")
        messagebox.showinfo(
            "OTP Sent",
            f"🔐 OTP sent to your email for ENCRYPTION\n\n📧 {email}"
        )

        #  Ask OTP
        entered = simpledialog.askstring(
            "OTP Verification",
            "Enter OTP",
            parent=self.root
        )

        if not entered:
            return

        #  Wrong OTP
        if not verify_otp(email, entered):
            messagebox.showerror("Error", "Invalid OTP")
            return
        
        try:
            for path in self.image_path:
                with open(path, "rb") as f:
                    data = f.read()

                encrypted = encrypt_image(data, self.user_password)

                with open(path, "wb") as f:
                    f.write(encrypted)
                
            messagebox.showinfo(
                "Encryption Complete",
                f" IMAGE ENCRYPTED SUCCESSFULLY!\n\n"
                f" File Location:\n{self.image_path}\n\n"
                f" Format: Binary (Wireshark compatible)\n"
                f" Original image is now encrypted\n\n"
                f" IMPORTANT:\n"
                f"• Do not modify the file\n"
                f"• Use same login to decrypt"
           )
            
            # Remove preview since image is now binary
            if self.preview_label and self.preview_label.winfo_exists():
                self.preview_label.config(image=None)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ---------- DECRYPT ----------

    def decrypt(self):
        
        if not self.image_path:
            messagebox.showerror("Error", "Select image first")
            return
        
        if not messagebox.askyesno("Confirm", "Do you want to decrypt this image?"):
            return

        #  Get email
        email = get_user_email(self.current_user)

        if not email:
            messagebox.showerror("Error", "No email found")
            return

        #  Send OTP
        send_otp(email, "decrypt")
        messagebox.showinfo(
            "OTP Sent",
            f"🔓 OTP sent to your email for DECRYPTION\n\n📧 {email}"
        )

        entered = simpledialog.askstring(
            "OTP Verification",
            "Enter OTP",
            parent=self.root
        )

        if not entered:
            return

        if not verify_otp(email, entered):
            messagebox.showerror("Error", "Invalid OTP")
            return

        try:
            for path in self.image_path:
                with open(path, "rb") as f:
                    data = f.read()

                decrypted = decrypt_image(data, self.user_password)

                with open(path, "wb") as f:
                    f.write(decrypted)

            messagebox.showinfo(
                "Decryption Complete",
                f" IMAGE DECRYPTED SUCCESSFULLY!\n\n"
                f" File Location:\n{self.image_path}\n\n"
                f" Image restored to original format\n\n"
                f" IMPORTANT:\n"
                f"• You can now view the image\n"
                f"• Keep your credentials secure"
            )

            # Show preview again
            img = Image.open(self.image_path[0])
            img = img.resize((200, 200))
            photo = ImageTk.PhotoImage(img)

            self.preview_label.config(image=photo)
            self.preview_label.image = photo

        except:
            messagebox.showerror("Error", "Decryption failed")

    def toggle_background(self):
        self.bg_toggled = not self.bg_toggled
        
        if self.bg_toggled:
            #  SET IMAGE AS BACKGROUND OF DASHBOARD
            bg = Image.open(r"C:\Users\Manasa\Documents\mini_project\mini_project\AES_image_encryption\background_image.jpg")
            bg = bg.resize((900, 600))
            self.dashboard_bg = ImageTk.PhotoImage(bg)

            self.main_area.config(bg="black")  # fallback color
            self.bg_dash_label = tk.Label(self.main_area, image=self.dashboard_bg)
            self.bg_dash_label.place(x=0, y=0, relwidth=1, relheight=1)
            self.bg_dash_label.lower()  # keep behind everything

        else:
            #  RESTORE ORIGINAL BLUE BACKGROUND
            self.main_area.config(bg="#0b1c2c")

            # remove all labels inside main_area that are background
            if hasattr(self, "bg_dash_label"):
                self.bg_dash_label.destroy()

    def toggle_theme(self):
        self.bg_toggled = not self.bg_toggled
        
        if self.bg_toggled:
            #  Light theme (WHITE CARD)
            self.card.config(bg="white")
        else:
            #  Dark theme (ORIGINAL COLOR)
            self.card.config(bg="#102a43")