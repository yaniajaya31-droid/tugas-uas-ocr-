import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import pytesseract
import cv2

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

class OCRApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi OCR - Pengolahan Citra Digital")
        self.root.geometry("1000x520")
        self.root.configure(bg="#f0f2f5")

        self.image_path = None

        header = tk.Label(
            root,
            text="APLIKASI PENGENALAN TULISAN (OCR)",
            bg="#2c3e50",
            fg="white",
            font=("Arial", 16, "bold"),
            pady=10
        )
        header.pack(fill=tk.X)

        main_frame = tk.Frame(root, bg="#f0f2f5")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        left_frame = tk.LabelFrame(
            main_frame,
            text="Citra Masukan",
            font=("Arial", 10, "bold"),
            bg="#f0f2f5",
            padx=10,
            pady=10
        )
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)

        btn_open = tk.Button(
            left_frame,
            text="Buka Citra",
            width=18,
            bg="#3498db",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.open_image
        )
        btn_open.pack(pady=5)

        btn_ocr = tk.Button(
            left_frame,
            text="Proses OCR",
            width=18,
            bg="#2ecc71",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.do_ocr
        )
        btn_ocr.pack(pady=5)

        self.image_label = tk.Label(
            left_frame,
            width=350,
            height=350,
            bg="white",
            relief="solid"
        )
        self.image_label.pack(pady=10)

        right_frame = tk.LabelFrame(
            main_frame,
            text="Hasil OCR",
            font=("Arial", 10, "bold"),
            bg="#f0f2f5",
            padx=10,
            pady=10
        )
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10)

        scrollbar = tk.Scrollbar(right_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.text_area = tk.Text(
            right_frame,
            wrap=tk.WORD,
            font=("Consolas", 10),
            yscrollcommand=scrollbar.set
        )
        self.text_area.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.text_area.yview)

    def open_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.jpg *.png *.bmp")]
        )
        if not file_path:
            return

        self.image_path = file_path
        img = Image.open(file_path)
        img = img.resize((350, 350))
        self.tk_img = ImageTk.PhotoImage(img)
        self.image_label.config(image=self.tk_img)

    def do_ocr(self):
        if not self.image_path:
            messagebox.showwarning("Peringatan", "Silakan pilih gambar terlebih dahulu!")
            return

        img = cv2.imread(self.image_path)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        result = pytesseract.image_to_string(gray)
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.END, result)


if __name__ == "__main__":
    root = tk.Tk()
    app = OCRApp(root)
    root.mainloop()