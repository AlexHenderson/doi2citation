import queue
import threading
import tkinter as tk
from tkinter import ttk

from . import main


class CitationGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("DOI to citation")
        root.columnconfigure(0, weight=1)
        root.rowconfigure(2, weight=1)

        self.doi = tk.StringVar()
        ttk.Label(root, text="DOI").grid(row=0, column=0, sticky="w", padx=12, pady=(12, 0))
        self.doi_entry = ttk.Entry(root, textvariable=self.doi, width=60)
        self.doi_entry.grid(row=1, column=0, sticky="ew", padx=12, pady=4)

        frame = ttk.LabelFrame(root, text="Citation")
        frame.grid(row=2, column=0, sticky="nsew", padx=12, pady=4)
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(0, weight=1)
        self.response = tk.Text(frame, height=8, width=60, wrap="word", state="disabled")
        self.response.grid(row=0, column=0, sticky="nsew", padx=4, pady=4)

        self.submit_button = ttk.Button(root, text="Generate citation", command=self.submit)
        self.submit_button.grid(row=3, column=0, sticky="e", padx=12, pady=(4, 12))
        self.doi_entry.focus_set()

        self.results: queue.Queue[str] = queue.Queue()

    def set_response(self, text: str) -> None:
        self.response.configure(state="normal")
        self.response.delete("1.0", "end")
        self.response.insert("1.0", text)
        self.response.configure(state="disabled")

    def submit(self) -> None:
        doi = self.doi.get().strip()
        if not doi:
            self.set_response("Enter a DOI.")
            return

        self.submit_button.configure(state="disabled")
        self.set_response("Retrieving citation...")
        threading.Thread(target=self.retrieve, args=(doi,), daemon=True).start()
        self.root.after(50, self.check_result)

    def retrieve(self, doi: str) -> None:
        try:
            result = main(doi)
        except Exception as error:
            result = f"Error retrieving DOI {doi}: {error}"
        self.results.put(result)

    def check_result(self) -> None:
        try:
            result = self.results.get_nowait()
        except queue.Empty:
            self.root.after(50, self.check_result)
            return

        self.set_response(result)
        self.submit_button.configure(state="normal")


def run() -> None:
    root = tk.Tk()
    CitationGUI(root)
    root.mainloop()


if __name__ == "__main__":
    run()
