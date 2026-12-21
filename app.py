import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import yt_dlp


class AudioDownloaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Audio Downloader")
        self.root.geometry("560x300")
        self.root.minsize(500, 280)

        self.url_var = tk.StringVar()
        self.folder_var = tk.StringVar(value=os.path.join(os.getcwd(), "downloads"))
        self.status_var = tk.StringVar(value="Pronto para começar.")

        container = ttk.Frame(root, padding=18)
        container.pack(fill="both", expand=True)

        ttk.Label(
            container,
            text="Audio Downloader",
            font=("Segoe UI", 17, "bold")
        ).pack(anchor="w", pady=(0, 14))

        ttk.Label(container, text="URL do vídeo:").pack(anchor="w")
        self.url_entry = ttk.Entry(container, textvariable=self.url_var)
        self.url_entry.pack(fill="x", pady=(4, 12))

        ttk.Label(container, text="Pasta de destino:").pack(anchor="w")
        folder_row = ttk.Frame(container)
        folder_row.pack(fill="x", pady=(4, 12))
        ttk.Entry(folder_row, textvariable=self.folder_var).pack(
            side="left", fill="x", expand=True
        )
        ttk.Button(folder_row, text="Escolher...", command=self.choose_folder).pack(
            side="left", padx=(8, 0)
        )

        self.download_button = ttk.Button(
            container, text="Baixar áudio", command=self.start_download
        )
        self.download_button.pack(anchor="w")

        self.progress = ttk.Progressbar(container, mode="indeterminate")
        self.progress.pack(fill="x", pady=(14, 8))

        ttk.Label(container, textvariable=self.status_var).pack(anchor="w")
        ttk.Label(
            container,
            text="Use apenas conteúdos que você tem autorização para baixar.",
            foreground="#666666",
            wraplength=510
        ).pack(anchor="w", pady=(12, 0))

    def choose_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_var.set(folder)

    def start_download(self):
        url = self.url_var.get().strip()
        folder = self.folder_var.get().strip()

        if not url:
            messagebox.showwarning("URL ausente", "Cole a URL de um vídeo.")
            return
        if not folder:
            messagebox.showwarning("Pasta ausente", "Escolha uma pasta de destino.")
            return

        os.makedirs(folder, exist_ok=True)
        self.download_button.config(state="disabled")
        self.progress.start(10)
        self.status_var.set("Preparando download...")

        thread = threading.Thread(
            target=self.download_audio, args=(url, folder), daemon=True
        )
        thread.start()

    def download_audio(self, url, folder):
        def progress_hook(data):
            if data.get("status") == "downloading":
                downloaded = data.get("_percent_str", "").strip()
                self.root.after(
                    0, lambda value=downloaded:
                    self.status_var.set(f"Baixando... {value}" if value else "Baixando...")
                )
            elif data.get("status") == "finished":
                self.root.after(0, lambda: self.status_var.set("Download concluído. Finalizando arquivo..."))

        options = {
            "format": "bestaudio/best",
            "outtmpl": os.path.join(folder, "%(title).150s.%(ext)s"),
            "noplaylist": True,
            "progress_hooks": [progress_hook],
            "quiet": True,
            "no_warnings": True,
        }

        try:
            with yt_dlp.YoutubeDL(options) as downloader:
                downloader.download([url])
            self.root.after(0, self.download_success)
        except Exception as error:
            message = str(error)
            self.root.after(0, lambda: self.download_error(message))

    def download_success(self):
        self.progress.stop()
        self.download_button.config(state="normal")
        self.status_var.set("Concluído! O arquivo foi salvo na pasta escolhida.")
        messagebox.showinfo("Sucesso", "Download concluído!")

    def download_error(self, message):
        self.progress.stop()
        self.download_button.config(state="normal")
        self.status_var.set("Ocorreu um erro durante o download.")
        messagebox.showerror("Erro", f"Não foi possível baixar o áudio:\n\n{message}")


if __name__ == "__main__":
    root = tk.Tk()
    app = AudioDownloaderApp(root)
    root.mainloop()
