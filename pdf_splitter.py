import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PyPDF2 import PdfReader, PdfWriter
import os
import fitz  # PyMuPDF
from PIL import Image, ImageTk
import threading
import time

class PDFSplitterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Page Splitter - Professional Edition")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        self.root.configure(bg="#0f1419")  # Dark background
        
        # Configure modern styling
        self.setup_styles()
        
        self.pdf_path: str | None = None
        self.output_dir: str | None = None
        self.num_pages = 0
        self.page_names = []
        self.page_images = []  # To store PhotoImage objects
        self.name_entries = {}  # Dictionary to store entries by page index
        self.page_checkboxes = []  # To store checkbox variables
        
        # Pagination settings
        self.pages_per_view = 20  # Show 20 pages at a time
        self.current_page_start = 0
        self.doc = None  # Store the document reference

        self.create_widgets()

    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configure modern button style
        self.style.configure("Modern.TButton", 
                           padding=(15, 10), 
                           relief="flat", 
                           background="#00d4aa", 
                           foreground="white", 
                           font=("Segoe UI", 11, "bold"),
                           borderwidth=0)
        self.style.map("Modern.TButton", 
                      background=[('active', '#00b894'), ('pressed', '#00a085')])
        
        # Configure secondary button style
        self.style.configure("Secondary.TButton", 
                           padding=(12, 8), 
                           relief="flat", 
                           background="#6c5ce7", 
                           foreground="white", 
                           font=("Segoe UI", 10, "bold"),
                           borderwidth=0)
        self.style.map("Secondary.TButton", 
                      background=[('active', '#5f3dc4'), ('pressed', '#4c63d2')])
        
        # Configure pagination button style
        self.style.configure("Pagination.TButton", 
                           padding=(10, 6), 
                           relief="flat", 
                           background="#4a5568", 
                           foreground="white", 
                           font=("Segoe UI", 10),
                           borderwidth=0)
        self.style.map("Pagination.TButton", 
                      background=[('active', '#2d3748'), ('pressed', '#1a202c')])
        
        # Configure label style
        self.style.configure("Modern.TLabel", 
                           background="#0f1419", 
                           foreground="#ddd", 
                           font=("Segoe UI", 10))
        
        # Configure entry style
        self.style.configure("Modern.TEntry", 
                           fieldbackground="#2d3748", 
                           foreground="#ffffff", 
                           insertcolor="#00d4aa",
                           borderwidth=1,
                           relief="solid")
        
        # Configure frame style
        self.style.configure("Modern.TFrame", 
                           background="#0f1419", 
                           relief="flat")

    def create_widgets(self):
        # Header frame with gradient-like effect
        header_frame = tk.Frame(self.root, bg="#1a202c", height=100)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, 
                              text="PDF Page Splitter", 
                              font=("Segoe UI", 28, "bold"), 
                              fg="#00d4aa", 
                              bg="#1a202c")
        title_label.pack(expand=True, pady=(15, 5))
        
        subtitle_label = tk.Label(header_frame, 
                                 text="Professional PDF splitting with preview and custom naming", 
                                 font=("Segoe UI", 12), 
                                 fg="#a0aec0", 
                                 bg="#1a202c")
        subtitle_label.pack()

        # Main container
        main_container = tk.Frame(self.root, bg="#0f1419")
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        # Left panel for controls
        left_panel = tk.Frame(main_container, bg="#1a202c", width=350)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 20))
        left_panel.pack_propagate(False)

        # Controls title
        controls_title = tk.Label(left_panel, 
                                 text="Controls", 
                                 font=("Segoe UI", 16, "bold"), 
                                 fg="#00d4aa", 
                                 bg="#1a202c")
        controls_title.pack(pady=(20, 15))

        # File selection
        file_frame = tk.Frame(left_panel, bg="#1a202c")
        file_frame.pack(fill=tk.X, padx=20, pady=(0, 15))

        self.select_pdf_btn = ttk.Button(file_frame, 
                                        text="📄 Select PDF File", 
                                        command=self.select_pdf, 
                                        style="Modern.TButton")
        self.select_pdf_btn.pack(fill=tk.X, pady=(0, 8))

        self.pdf_label = tk.Label(file_frame, 
                                 text="No PDF selected", 
                                 font=("Segoe UI", 9), 
                                 fg="#a0aec0", 
                                 bg="#1a202c",
                                 wraplength=300)
        self.pdf_label.pack(fill=tk.X)

        # Directory selection
        dir_frame = tk.Frame(left_panel, bg="#1a202c")
        dir_frame.pack(fill=tk.X, padx=20, pady=(0, 15))

        self.select_dir_btn = ttk.Button(dir_frame, 
                                        text="📁 Select Output Directory", 
                                        command=self.select_output_dir, 
                                        style="Modern.TButton")
        self.select_dir_btn.pack(fill=tk.X, pady=(0, 8))

        self.dir_label = tk.Label(dir_frame, 
                                 text="No directory selected", 
                                 font=("Segoe UI", 9), 
                                 fg="#a0aec0", 
                                 bg="#1a202c",
                                 wraplength=300)
        self.dir_label.pack(fill=tk.X)

        # Page range selection
        range_frame = tk.Frame(left_panel, bg="#1a202c")
        range_frame.pack(fill=tk.X, padx=20, pady=(0, 15))

        range_label = tk.Label(range_frame, 
                              text="Pages per view:", 
                              font=("Segoe UI", 12, "bold"), 
                              fg="#ddd", 
                              bg="#1a202c")
        range_label.pack(pady=(0, 8))

        pages_var = tk.StringVar(value="20")
        pages_combo = ttk.Combobox(range_frame, 
                                  textvariable=pages_var,
                                  values=["10", "20", "50", "100"],
                                  state="readonly",
                                  width=10)
        pages_combo.pack()
        pages_combo.bind("<<ComboboxSelected>>", lambda e: self.update_pages_per_view(int(pages_var.get())))

        # Selection controls
        selection_frame = tk.Frame(left_panel, bg="#1a202c")
        selection_frame.pack(fill=tk.X, padx=20, pady=(0, 15))

        selection_label = tk.Label(selection_frame, 
                                  text="Quick Selection", 
                                  font=("Segoe UI", 12, "bold"), 
                                  fg="#ddd", 
                                  bg="#1a202c")
        selection_label.pack(pady=(0, 8))

        select_all_btn = ttk.Button(selection_frame, 
                                   text="✓ Select All", 
                                   command=self.select_all_pages, 
                                   style="Secondary.TButton")
        select_all_btn.pack(fill=tk.X, pady=(0, 5))

        deselect_all_btn = ttk.Button(selection_frame, 
                                     text="✗ Deselect All", 
                                     command=self.deselect_all_pages, 
                                     style="Secondary.TButton")
        deselect_all_btn.pack(fill=tk.X)

        # Split button
        split_frame = tk.Frame(left_panel, bg="#1a202c")
        split_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=20, pady=20)

        self.split_btn = ttk.Button(split_frame, 
                                   text="✂️ Split Selected Pages", 
                                   command=self.split_pdf, 
                                   state=tk.DISABLED, 
                                   style="Modern.TButton")
        self.split_btn.pack(fill=tk.X)

        # Right panel for preview
        right_panel = tk.Frame(main_container, bg="#0f1419")
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Preview title and pagination
        preview_header = tk.Frame(right_panel, bg="#0f1419")
        preview_header.pack(fill=tk.X, pady=(0, 15))

        preview_title = tk.Label(preview_header, 
                                text="Page Preview & Naming", 
                                font=("Segoe UI", 16, "bold"), 
                                fg="#00d4aa", 
                                bg="#0f1419")
        preview_title.pack(side=tk.LEFT)

        # Pagination controls
        self.pagination_frame = tk.Frame(preview_header, bg="#0f1419")
        self.pagination_frame.pack(side=tk.RIGHT)

        # Scrollable preview area
        canvas_frame = tk.Frame(right_panel, bg="#0f1419")
        canvas_frame.pack(fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(canvas_frame, 
                               bg="#0f1419", 
                               highlightthickness=0,
                               borderwidth=0)
        
        # Modern scrollbar
        scrollbar = tk.Scrollbar(canvas_frame, 
                                orient="vertical", 
                                command=self.canvas.yview,
                                bg="#00d4aa",
                                troughcolor="#2d3748",
                                activebackground="#00b894",
                                width=16)
        
        self.scrollable_frame = tk.Frame(self.canvas, bg="#0f1419")

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side="left", fill=tk.BOTH, expand=True)
        scrollbar.pack(side="right", fill="y")

        # Bind mouse wheel
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.root.bind("<MouseWheel>", self._on_mousewheel)

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")

    def update_pages_per_view(self, new_value):
        self.pages_per_view = new_value
        if self.doc:
            self.current_page_start = 0
            self.load_current_page_range()

    def create_pagination_controls(self):
        # Clear existing pagination controls
        for widget in self.pagination_frame.winfo_children():
            widget.destroy()

        if self.num_pages <= self.pages_per_view:
            return

        total_pages = (self.num_pages + self.pages_per_view - 1) // self.pages_per_view
        current_page = self.current_page_start // self.pages_per_view + 1

        # Previous button
        if self.current_page_start > 0:
            prev_btn = ttk.Button(self.pagination_frame, 
                                 text="◀ Prev", 
                                 command=self.prev_page_range,
                                 style="Pagination.TButton")
            prev_btn.pack(side=tk.LEFT, padx=(0, 5))

        # Page info
        page_info = tk.Label(self.pagination_frame, 
                            text=f"Page {current_page} of {total_pages}", 
                            font=("Segoe UI", 10), 
                            fg="#a0aec0", 
                            bg="#0f1419")
        page_info.pack(side=tk.LEFT, padx=10)

        # Next button
        if self.current_page_start + self.pages_per_view < self.num_pages:
            next_btn = ttk.Button(self.pagination_frame, 
                                 text="Next ▶", 
                                 command=self.next_page_range,
                                 style="Pagination.TButton")
            next_btn.pack(side=tk.LEFT, padx=(5, 0))

    def prev_page_range(self):
        if self.current_page_start > 0:
            self.current_page_start = max(0, self.current_page_start - self.pages_per_view)
            self.load_current_page_range()

    def next_page_range(self):
        if self.current_page_start + self.pages_per_view < self.num_pages:
            self.current_page_start = min(self.num_pages - self.pages_per_view, 
                                         self.current_page_start + self.pages_per_view)
            self.load_current_page_range()

    def select_all_pages(self):
        for var in self.page_checkboxes:
            var.set(True)

    def deselect_all_pages(self):
        for var in self.page_checkboxes:
            var.set(False)

    def select_pdf(self):
        self.pdf_path = filedialog.askopenfilename(
            title="Select PDF File",
            filetypes=[("PDF Files", "*.pdf")]
        )
        if self.pdf_path:
            filename = os.path.basename(self.pdf_path)
            self.pdf_label.config(text=f"✓ {filename}")
            self.load_pdf_info()
            self.check_ready()

    def load_pdf_info(self):
        """Load PDF info and initialize pagination"""
        try:
            if self.doc:
                self.doc.close()
            
            self.doc = fitz.open(self.pdf_path)
            self.num_pages = len(self.doc)
            self.page_names = [f"page_{i+1}.pdf" for i in range(self.num_pages)]
            
            # Initialize all checkbox variables
            self.page_checkboxes = [tk.BooleanVar(value=True) for _ in range(self.num_pages)]
            self.name_entries = {}  # Dictionary for entries
            
            self.current_page_start = 0
            self.load_current_page_range()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load PDF: {str(e)}")

    def load_current_page_range(self):
        """Load and display only the current page range"""
        # Clear existing widgets
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        # Show loading message for large ranges
        if self.pages_per_view > 50:
            loading_label = tk.Label(self.scrollable_frame, 
                                   text="Loading pages...", 
                                   font=("Segoe UI", 12), 
                                   fg="#a0aec0", 
                                   bg="#0f1419")
            loading_label.pack(pady=50)
            self.root.update()

        end_page = min(self.current_page_start + self.pages_per_view, self.num_pages)
        
        for i in range(self.current_page_start, end_page):
            self.create_page_card(i)

        # Update pagination controls
        self.create_pagination_controls()
        
        # Clear loading message
        if self.pages_per_view > 50:
            loading_label.destroy()

    def create_page_card(self, page_index):
        """Create a card for a specific page"""
        try:
            if self.doc is None:
                return
            page = self.doc.load_page(page_index)
            pix = page.get_pixmap(matrix=fitz.Matrix(0.25, 0.25))  # Smaller for faster loading
            img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            photo = ImageTk.PhotoImage(img)
            
            # Store the image reference
            if len(self.page_images) <= page_index:
                self.page_images.extend([None] * (page_index - len(self.page_images) + 1))
            self.page_images[page_index] = photo

            # Modern card for each page
            card = tk.Frame(self.scrollable_frame, 
                           bg="#1a202c", 
                           relief="solid", 
                           bd=1)
            card.pack(fill=tk.X, pady=10, padx=10)

            # Card content
            content_frame = tk.Frame(card, bg="#1a202c")
            content_frame.pack(fill=tk.X, padx=20, pady=20)

            # Top row: checkbox and page title
            top_row = tk.Frame(content_frame, bg="#1a202c")
            top_row.pack(fill=tk.X, pady=(0, 15))

            # Create a more reliable checkbox
            checkbox_frame_inner = tk.Frame(top_row, bg="#1a202c")
            checkbox_frame_inner.pack(side=tk.LEFT, padx=(0, 10))
            
            checkbox = tk.Checkbutton(checkbox_frame_inner,
                                    variable=self.page_checkboxes[page_index],
                                    text="",
                                    bg="#1a202c",
                                    fg="#ffffff",
                                    selectcolor="#00d4aa",
                                    activebackground="#1a202c",
                                    activeforeground="#ffffff",
                                    font=("Arial", 12),
                                    borderwidth=0,
                                    highlightthickness=0,
                                    relief="flat",
                                    cursor="hand2")
            checkbox.pack()

            page_title = tk.Label(top_row, 
                                 text=f"Page {page_index + 1}", 
                                 font=("Segoe UI", 14, "bold"), 
                                 fg="#00d4aa", 
                                 bg="#1a202c")
            page_title.pack(side=tk.LEFT, padx=(10, 0))

            # Content row: image and naming
            content_row = tk.Frame(content_frame, bg="#1a202c")
            content_row.pack(fill=tk.X)

            # Image
            img_frame = tk.Frame(content_row, bg="#2d3748", relief="solid", bd=2)
            img_frame.pack(side=tk.LEFT, padx=(0, 20))

            img_label = tk.Label(img_frame, image=photo, bg="#2d3748")
            img_label.pack(padx=5, pady=5)

            # Naming section
            naming_frame = tk.Frame(content_row, bg="#1a202c")
            naming_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)

            name_label = tk.Label(naming_frame, 
                                 text="Output filename:", 
                                 font=("Segoe UI", 11, "bold"), 
                                 fg="#ddd", 
                                 bg="#1a202c")
            name_label.pack(anchor=tk.W, pady=(0, 8))

            entry = ttk.Entry(naming_frame, 
                             font=("Segoe UI", 11), 
                             style="Modern.TEntry")
            entry.insert(0, self.page_names[page_index])
            entry.pack(fill=tk.X)
            
            # Store the entry reference
            self.name_entries[page_index] = entry

            # Bind mouse wheel to card
            card.bind("<MouseWheel>", self._on_mousewheel)
            content_frame.bind("<MouseWheel>", self._on_mousewheel)

        except Exception as e:
            print(f"Error creating card for page {page_index + 1}: {e}")

    def select_output_dir(self):
        self.output_dir = filedialog.askdirectory(title="Select Output Directory")
        if self.output_dir:
            self.dir_label.config(text=f"✓ {self.output_dir}")
            self.check_ready()

    def check_ready(self):
        if self.pdf_path and self.output_dir and self.num_pages > 0:
            self.split_btn.config(state=tk.NORMAL)
        else:
            self.split_btn.config(state=tk.DISABLED)

    def split_pdf(self):
        if self.pdf_path is None or self.output_dir is None:
            messagebox.showerror("Error", "Please select both PDF file and output directory")
            return

        # Get selected pages and their names
        selected_pages = []
        selected_names = []
        
        for i, checkbox_var in enumerate(self.page_checkboxes):
            if checkbox_var.get():
                # Get the name from the entry if it exists, otherwise use default
                if i in self.name_entries:
                    name = self.name_entries[i].get().strip()
                else:
                    name = self.page_names[i]
                
                if not name:
                    messagebox.showerror("Error", f"Filename for page {i+1} cannot be empty")
                    return
                if not name.endswith('.pdf'):
                    messagebox.showerror("Error", f"Filename for page {i+1} must end with .pdf")
                    return
                selected_pages.append(i)
                selected_names.append(name)

        if not selected_pages:
            messagebox.showerror("Error", "No pages selected for splitting")
            return

        reader = PdfReader(self.pdf_path)
        try:
            success_count = 0
            for page_index, filename in zip(selected_pages, selected_names):
                writer = PdfWriter()
                writer.add_page(reader.pages[page_index])
                output_path = os.path.join(self.output_dir, filename)
                
                # Check if file already exists
                if os.path.exists(output_path):
                    result = messagebox.askyesno("File Exists", 
                                               f"File '{filename}' already exists. Overwrite?")
                    if not result:
                        continue
                
                with open(output_path, "wb") as output_file:
                    writer.write(output_file)
                success_count += 1
                
            messagebox.showinfo("Success", 
                               f"PDF split successfully!\n{success_count} pages saved to:\n{self.output_dir}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to split PDF: {str(e)}")

    def __del__(self):
        if self.doc:
            self.doc.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = PDFSplitterApp(root)
    root.mainloop()