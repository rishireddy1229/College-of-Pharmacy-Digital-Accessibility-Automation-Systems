import tkinter as tk
from tkinter import filedialog, messagebox
import asyncio
import edge_tts
import os
import tempfile
import subprocess

VOICES = [
    "en-US-JennyNeural",
    "en-US-GuyNeural",
    "en-US-AriaNeural",
    "en-GB-RyanNeural"
]

class TTSApp:
    def __init__(self, root):
        self.root = root
        self.root.title("UH College of Pharmacy - Text to Speech")
        self.root.geometry("750x550")

        # ---------------- STEP 1 ----------------
        # ---------------- STEP 1 ----------------
        step1_frame = tk.Frame(root)
        step1_frame.pack(fill="x", padx=10, pady=5)

        step1_label = tk.Label(step1_frame, text="STEP 1: Enter your text below or ")
        step1_label.pack(side="left")

        upload_button = tk.Button(step1_frame, text="Upload .txt File", command=self.upload_file)
        upload_button.pack(side="left")
        self.text_area = tk.Text(root, height=15)
        self.text_area.pack(fill="both", padx=10, pady=5)

       # ---------------- VOICE SECTION ----------------
        voice_frame = tk.Frame(root)
        voice_frame.pack(anchor="w", padx=10, pady=5)

        tk.Label(voice_frame, text="Select a voice:").pack(side="left")

        self.voice_var = tk.StringVar(value=VOICES[0])
        tk.OptionMenu(voice_frame, self.voice_var, *VOICES).pack(side="left", padx=10)

        tk.Button(voice_frame, text="🔊 Preview Voice", command=self.preview_voice).pack(side="left")

        # ---------------- STEP 2 ----------------
        tk.Label(root, text="STEP 2: Choose location to save.").pack(anchor="w", padx=10, pady=(15, 5))
        tk.Button(root, text="Browse", command=self.browse_location).pack(anchor="w", padx=10)

        # ---------------- STEP 3 ----------------
        tk.Label(root, text="STEP 3: Enter file name (without extension and files with same name will be overwritten ).").pack(anchor="w", padx=10, pady=(15, 5))

        step3_frame = tk.Frame(root)
        step3_frame.pack(anchor="w", padx=10)

        self.filename_entry = tk.Entry(step3_frame, width=40)
        self.filename_entry.pack(side="left")

        tk.Button(step3_frame, text="Convert & Save", command=self.convert).pack(side="left", padx=10)

        # ---------------- FOOTER ----------------
        footer_frame = tk.Frame(root)
        footer_frame.pack(side="bottom", fill="x", pady=10)

        tk.Label(
            footer_frame,
            text="University of Houston, College of Pharmacy",
        ).pack(anchor="w", padx=10)

        tk.Label(
            footer_frame,
            text="Information Technology",
        ).pack(anchor="w", padx=10)
        self.save_path = ""

    def upload_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
        if file_path:
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()
                self.text_area.delete("1.0", tk.END)
                self.text_area.insert(tk.END, content)

    def browse_location(self):
        self.save_path = filedialog.askdirectory()

    async def generate_audio(self, text, voice, filepath):
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(filepath)

    def preview_voice(self):
        text = self.text_area.get("1.0", tk.END).strip()
        voice = self.voice_var.get()

        if not text:
            messagebox.showerror("Error", "Please enter text to preview.")
            return

        temp_file = os.path.join(tempfile.gettempdir(), "preview.mp3")
        asyncio.run(self.generate_audio(text, voice, temp_file))
        subprocess.run(["start", temp_file], shell=True)

    def convert(self):
        text = self.text_area.get("1.0", tk.END).strip()
        voice = self.voice_var.get()
        filename = self.filename_entry.get().strip()

        if not text:
            messagebox.showerror("Error", "Please enter text.")
            return

        if not self.save_path:
            messagebox.showerror("Error", "Please select save location.")
            return

        if not filename:
            messagebox.showerror("Error", "Please enter file name.")
            return

        filepath = os.path.join(self.save_path, filename + ".mp3")
        asyncio.run(self.generate_audio(text, voice, filepath))

        messagebox.showinfo("Success", "Audio file saved successfully!")

if __name__ == "__main__":
    root = tk.Tk()
    app = TTSApp(root)
    root.mainloop()