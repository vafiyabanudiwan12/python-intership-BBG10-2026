import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
from pathlib import Path

PRESETS = {
    "Passport - 35 x 45 mm": (35, 45),
    "Visa - 50 x 50 mm": (50, 50),
    "ID Card - 35 x 45 mm": (35, 45),
    "Custom": (35, 45),
}

class PassportMaker:
    def __init__(self, root):
        self.root = root
        self.root.title("Automatic Passport Photo Maker")
        self.root.geometry("950x600")
        self.image = None
        self.image_path = None
        self.preview_photo = None

        # ---- LEFT CONTROLS ----
        left = tk.Frame(root, padx=12, pady=10)
        left.pack(side="left", fill="y")

        tk.Button(left, text="1. Choose Photograph", bg="#2196F3", fg="white",
                  font=("Arial", 11, "bold"), command=self.load_image).pack(fill="x", pady=5)
        self.lbl_file = tk.Label(left, text="No photo selected", wraplength=250, fg="grey")
        self.lbl_file.pack()

        tk.Label(left, text="Preset:").pack(anchor="w", pady=(10, 0))
        self.preset_var = tk.StringVar(value="Passport - 35 x 45 mm")
        self.preset_box = ttk.Combobox(left, textvariable=self.preset_var,
                                        values=list(PRESETS.keys()), state="readonly", width=32)
        self.preset_box.pack(fill="x")
        self.preset_box.bind("<<ComboboxSelected>>", self.apply_preset)

        tk.Label(left, text="Width:").pack(anchor="w", pady=(10, 0))
        self.width_entry = tk.Entry(left); self.width_entry.insert(0, "35"); self.width_entry.pack(fill="x")
        tk.Label(left, text="Height:").pack(anchor="w")
        self.height_entry = tk.Entry(left); self.height_entry.insert(0, "45"); self.height_entry.pack(fill="x")

        tk.Label(left, text="Unit:").pack(anchor="w", pady=(10, 0))
        self.unit_var = tk.StringVar(value="mm")
        for u in ["mm", "inch", "pixel"]:
            tk.Radiobutton(left, text=u, variable=self.unit_var, value=u,
                           command=self.update_preview).pack(anchor="w")

        tk.Label(left, text="Resolution - DPI:").pack(anchor="w", pady=(10, 0))
        self.dpi_entry = tk.Entry(left); self.dpi_entry.insert(0, "300"); self.dpi_entry.pack(fill="x")
        tk.Label(left, text="Example: 35mm, 300 DPI = 413 pixels", fg="grey", font=("Arial", 8)).pack(anchor="w")

        tk.Label(left, text="Mode:").pack(anchor="w", pady=(10, 0))
        self.mode_var = tk.StringVar(value="Crop to Fill")
        for m in ["Crop to Fill", "Fit (White Background)", "Stretch (Explicit)"]:
            tk.Radiobutton(left, text=m, variable=self.mode_var, value=m,
                           command=self.update_preview).pack(anchor="w")

        tk.Label(left, text="Crop Position - Left / Right:").pack(anchor="w", pady=(10, 0))
        self.crop_x = tk.Scale(left, from_=0, to=100, orient="horizontal", command=lambda e: self.update_preview())
        self.crop_x.set(50); self.crop_x.pack(fill="x")

        tk.Label(left, text="Crop Position - Up / Down:").pack(anchor="w")
        self.crop_y = tk.Scale(left, from_=0, to=100, orient="horizontal", command=lambda e: self.update_preview())
        self.crop_y.set(50); self.crop_y.pack(fill="x")

        tk.Button(left, text="2. Preview", bg="#4CAF50", fg="white", font=("Arial", 11, "bold"),
                  command=self.update_preview).pack(fill="x", pady=(12, 5))
        tk.Button(left, text="3. Save Single Photo", bg="#FF9800", fg="white",
                  command=self.save_single).pack(fill="x", pady=3)
        tk.Button(left, text="4. Save Print Sheet (4x6)", bg="#9C27B0", fg="white",
                  command=self.save_sheet).pack(fill="x", pady=3)

        # ---- RIGHT PREVIEW ----
        right = tk.Frame(root, padx=12, pady=10)
        right.pack(side="right", fill="both", expand=True)
        tk.Label(right, text="Crop Preview - What you see is what will be saved",
                 font=("Arial", 12, "bold")).pack()
        self.preview_label = tk.Label(right, text="Select a photo", bg="#eeeeee",
                                      width=50, height=20)
        self.preview_label.pack(pady=10, fill="both", expand=True)
        self.info_label = tk.Label(right, text="", fg="green", font=("Arial", 10))
        self.info_label.pack()

    # ---------- LOGIC ----------
    def apply_preset(self, event=None):
        w, h = PRESETS[self.preset_var.get()]
        self.width_entry.delete(0, tk.END); self.width_entry.insert(0, str(w))
        self.height_entry.delete(0, tk.END); self.height_entry.insert(0, str(h))
        self.unit_var.set("mm")
        self.update_preview()

    def load_image(self):
        path = filedialog.askopenfilename(
            filetypes=[("Images", "*.jpg *.jpeg *.png *.webp *.bmp")])
        if not path:
            return
        try:
            self.image = Image.open(path).convert("RGB")
            self.image_path = Path(path)
            self.lbl_file.config(text=f"Selected: {self.image_path.name}\nSize: {self.image.size[0]} x {self.image.size[1]} px")
            self.update_preview()
        except Exception as e:
            messagebox.showerror("Error", f"Could not open the photo:\n{e}")

    def get_target_pixels(self):
        """Convert user Width / Height / Unit / DPI into pixels. Main formula for viva."""
        try:
            w = float(self.width_entry.get())
            h = float(self.height_entry.get())
            dpi = float(self.dpi_entry.get())
        except ValueError:
            raise ValueError("Enter only numbers for Width, Height and DPI.")
        if w <= 0 or h <= 0:
            raise ValueError("Width and Height must be greater than 0.")
        if dpi < 50 or dpi > 1200:
            raise ValueError("Keep DPI between 50 and 1200.")
        unit = self.unit_var.get()
        if unit == "mm":
            # Pixels = mm / 25.4 * DPI
            tw, th = int(w / 25.4 * dpi), int(h / 25.4 * dpi)
        elif unit == "inch":
            tw, th = int(w * dpi), int(h * dpi)
        else:
            tw, th = int(w), int(h)
        if tw < 50 or th < 50 or tw > 5000 or th > 5000:
            raise ValueError("Final size is too small or too large. Check the dimensions.")
        return tw, th, int(dpi)

    def make_result(self, tw, th):
        img = self.image.copy()  # Work on a copy, never touch the original
        mode = self.mode_var.get()
        if mode == "Stretch (Explicit)":
            # Stretch happens only when the user explicitly selects Stretch
            return img.resize((tw, th), Image.LANCZOS)
        if mode == "Fit (White Background)":
            bg = Image.new("RGB", (tw, th), "white")
            temp = img.copy()
            temp.thumbnail((tw, th), Image.LANCZOS)  # Aspect ratio is preserved
            bg.paste(temp, ((tw - temp.size[0]) // 2, (th - temp.size[1]) // 2))
            return bg
        # Default: Crop to Fill - Crop to the target aspect ratio, do NOT stretch
        target_aspect = tw / th
        w, h = img.size
        if w / h > target_aspect:
            crop_w = int(h * target_aspect); crop_h = h
        else:
            crop_w = w; crop_h = int(w / target_aspect)
        left = int((w - crop_w) * self.crop_x.get() / 100)
        top = int((h - crop_h) * self.crop_y.get() / 100)
        cropped = img.crop((left, top, left + crop_w, top + crop_h))
        return cropped.resize((tw, th), Image.LANCZOS)

    def update_preview(self):
        if self.image is None:
            return
        try:
            tw, th, dpi = self.get_target_pixels()
            result = self.make_result(tw, th)
        except ValueError as e:
            self.info_label.config(text=str(e), fg="red")
            return
        # Small copy for preview only, full size is used for saving
        show = result.copy()
        show.thumbnail((420, 500), Image.LANCZOS)
        self.preview_photo = ImageTk.PhotoImage(show)
        self.preview_label.config(image=self.preview_photo, text="")
        self.info_label.config(text=f"Final Output: {tw} x {th} px | {dpi} DPI | Mode: {self.mode_var.get()}", fg="green")

    def save_single(self):
        if self.image is None:
            messagebox.showwarning("No Photo", "Please select a photo first."); return
        try:
            tw, th, dpi = self.get_target_pixels()
            result = self.make_result(tw, th)
        except ValueError as e:
            messagebox.showerror("Dimension Error", str(e)); return
        path = filedialog.asksaveasfilename(defaultextension=".jpg",
            filetypes=[("JPEG", "*.jpg"), ("PNG", "*.png")])
        if path:
            result.save(path, dpi=(dpi, dpi))
            messagebox.showinfo("Saved!", f"Saved: {Path(path).name}\nSize: {tw} x {th} px\nOriginal photo is unchanged.")

    def save_sheet(self):
        """4x6 inch print sheet - multiple copies with a white gap"""
        if self.image is None:
            messagebox.showwarning("No Photo", "Please select a photo first."); return
        try:
            tw, th, dpi = self.get_target_pixels()
            single = self.make_result(tw, th)
        except ValueError as e:
            messagebox.showerror("Dimension Error", str(e)); return
        path = filedialog.asksaveasfilename(defaultextension=".jpg",
            filetypes=[("JPEG", "*.jpg"), ("PNG", "*.png")])
        if not path:
            return
        sheet_w, sheet_h = int(4 * dpi), int(6 * dpi)  # 4x6 inch
        gap = int(0.1 * dpi)
        sheet = Image.new("RGB", (sheet_w, sheet_h), "white")
        cols = sheet_w // (tw + gap); rows = sheet_h // (th + gap)
        for r in range(rows):
            for c in range(cols):
                x, y = c * (tw + gap), r * (th + gap)
                if x + tw <= sheet_w and y + th <= sheet_h:
                    sheet.paste(single, (x, y))
        sheet.save(path, dpi=(dpi, dpi))
        messagebox.showinfo("Sheet Saved!", f"Print Sheet: {cols} x {rows} = {cols*rows} copies\nSize: 4 x 6 inch")

if __name__ == "__main__":
    root = tk.Tk()
    PassportMaker(root)
    root.mainloop()