import os
import subprocess
import sys
import threading
import time
from tkinter import filedialog, messagebox

import customtkinter as ctk
from pypdf import PdfReader, PdfWriter
from tkinterdnd2 import DND_FILES, TkinterDnD


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class PDFCutterApp:
    def __init__(self):
        self.root = TkinterDnD.Tk()
        self.root.title("PDF Cutter Pro")
        self.root.geometry("920x760")
        self.root.minsize(920, 760)
        self.root.resizable(False, False)
        self.root.configure(bg="#101418")

        self.colors = {
            "bg": "#101418",
            "surface": "#171d24",
            "surface_2": "#1e2630",
            "surface_3": "#242e3a",
            "border": "#334155",
            "text": "#f8fafc",
            "muted": "#94a3b8",
            "muted_2": "#64748b",
            "blue": "#3b82f6",
            "blue_hover": "#2563eb",
            "teal": "#14b8a6",
            "green": "#22c55e",
            "amber": "#f59e0b",
            "red": "#ef4444",
        }

        self.current_file = None
        self.current_pdf_reader = None
        self.is_loading = False

        self.create_widgets()

    def create_widgets(self):
        main = ctk.CTkFrame(self.root, fg_color=self.colors["bg"], corner_radius=0)
        main.pack(fill="both", expand=True)

        header = ctk.CTkFrame(main, height=92, fg_color=self.colors["surface"], corner_radius=0)
        header.pack(fill="x")
        header.pack_propagate(False)

        brand = ctk.CTkFrame(header, fg_color="transparent")
        brand.pack(side="left", padx=32, pady=18)

        logo = ctk.CTkFrame(brand, width=52, height=52, fg_color=self.colors["blue"], corner_radius=14)
        logo.pack(side="left")
        logo.pack_propagate(False)
        ctk.CTkLabel(
            logo,
            text="PDF",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="white",
        ).pack(expand=True)

        title_group = ctk.CTkFrame(brand, fg_color="transparent")
        title_group.pack(side="left", padx=(14, 0))

        ctk.CTkLabel(
            title_group,
            text="PDF Cutter Pro",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=self.colors["text"],
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_group,
            text="Cắt nhanh một đoạn trang từ file PDF",
            font=ctk.CTkFont(size=13),
            text_color=self.colors["muted"],
        ).pack(anchor="w", pady=(3, 0))

        self.header_state = ctk.CTkLabel(
            header,
            text="Sẵn sàng",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#bbf7d0",
            fg_color="#12362f",
            corner_radius=999,
            padx=18,
            pady=8,
        )
        self.header_state.pack(side="right", padx=32)

        content = ctk.CTkFrame(main, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=32, pady=28)
        content.grid_columnconfigure(0, weight=1)
        content.grid_columnconfigure(1, weight=0)
        content.grid_rowconfigure(0, weight=1)

        left = ctk.CTkFrame(content, fg_color="transparent")
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 22))

        right = ctk.CTkFrame(content, width=330, fg_color=self.colors["surface"], corner_radius=16)
        right.grid(row=0, column=1, sticky="ns")
        right.grid_propagate(False)

        self.create_upload_panel(left)
        self.create_file_panel(left)
        self.create_settings_panel(right)
        self.create_status_bar(main)

    def create_upload_panel(self, parent):
        self.drop_frame = ctk.CTkFrame(
            parent,
            height=340,
            fg_color=self.colors["surface"],
            border_width=1,
            border_color=self.colors["border"],
            corner_radius=18,
        )
        self.drop_frame.pack(fill="x")
        self.drop_frame.pack_propagate(False)

        top_line = ctk.CTkFrame(self.drop_frame, fg_color="transparent")
        top_line.pack(fill="x", padx=24, pady=(22, 0))

        ctk.CTkLabel(
            top_line,
            text="Tài liệu đầu vào",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=self.colors["text"],
        ).pack(side="left")

        ctk.CTkLabel(
            top_line,
            text=".pdf",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#bfdbfe",
            fg_color="#1d3b65",
            corner_radius=999,
            padx=12,
            pady=5,
        ).pack(side="right")

        center = ctk.CTkFrame(self.drop_frame, fg_color="transparent")
        center.pack(expand=True, fill="both", padx=28, pady=18)

        icon_wrap = ctk.CTkFrame(center, width=86, height=86, fg_color="#0f2f35", corner_radius=24)
        icon_wrap.pack(pady=(8, 18))
        icon_wrap.pack_propagate(False)
        ctk.CTkLabel(
            icon_wrap,
            text="PDF",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="#7dd3fc",
        ).pack(expand=True)

        self.drop_text = ctk.CTkLabel(
            center,
            text="Kéo thả file PDF vào đây",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color=self.colors["text"],
        )
        self.drop_text.pack()

        self.drop_subtext = ctk.CTkLabel(
            center,
            text="hoặc chọn file từ máy tính",
            font=ctk.CTkFont(size=13),
            text_color=self.colors["muted"],
        )
        self.drop_subtext.pack(pady=(6, 18))

        choose_button = ctk.CTkButton(
            center,
            text="Chọn PDF",
            width=150,
            height=42,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color=self.colors["blue"],
            hover_color=self.colors["blue_hover"],
            corner_radius=10,
            command=self.browse_file,
        )
        choose_button.pack()

        for widget in (self.drop_frame, center, self.drop_text, self.drop_subtext, icon_wrap):
            widget.bind("<Button-1>", lambda _event: self.browse_file())
            self.register_drop_target(widget)

    def create_file_panel(self, parent):
        self.file_frame = ctk.CTkFrame(
            parent,
            fg_color=self.colors["surface"],
            border_width=1,
            border_color=self.colors["border"],
            corner_radius=18,
        )

        file_header = ctk.CTkFrame(self.file_frame, fg_color="transparent")
        file_header.pack(fill="x", padx=22, pady=(20, 12))

        file_badge = ctk.CTkFrame(file_header, width=48, height=48, fg_color=self.colors["surface_3"], corner_radius=14)
        file_badge.pack(side="left")
        file_badge.pack_propagate(False)
        ctk.CTkLabel(
            file_badge,
            text="DOC",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#bfdbfe",
        ).pack(expand=True)

        file_info = ctk.CTkFrame(file_header, fg_color="transparent")
        file_info.pack(side="left", fill="x", expand=True, padx=(14, 14))

        self.file_name_label = ctk.CTkLabel(
            file_info,
            text="",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color=self.colors["text"],
            anchor="w",
        )
        self.file_name_label.pack(anchor="w", fill="x")

        self.file_size_label = ctk.CTkLabel(
            file_info,
            text="",
            font=ctk.CTkFont(size=12),
            text_color=self.colors["muted"],
            anchor="w",
        )
        self.file_size_label.pack(anchor="w", pady=(3, 0))

        self.page_count_label = ctk.CTkLabel(
            file_header,
            text="-- trang",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#7dd3fc",
            fg_color="#13313a",
            corner_radius=999,
            padx=12,
            pady=6,
        )
        self.page_count_label.pack(side="right")

        self.progress_frame = ctk.CTkFrame(self.file_frame, fg_color="transparent")
        self.progress_frame.pack(fill="x", padx=22, pady=(0, 20))

        self.progress_label = ctk.CTkLabel(
            self.progress_frame,
            text="Đang phân tích file PDF...",
            font=ctk.CTkFont(size=12),
            text_color=self.colors["muted"],
        )
        self.progress_label.pack(anchor="w")

        self.progress_bar = ctk.CTkProgressBar(
            self.progress_frame,
            height=8,
            corner_radius=6,
            fg_color="#0f172a",
            progress_color=self.colors["teal"],
        )
        self.progress_bar.pack(fill="x", pady=(9, 7))
        self.progress_bar.set(0)

        self.speed_label = ctk.CTkLabel(
            self.progress_frame,
            text="",
            font=ctk.CTkFont(size=11),
            text_color=self.colors["muted_2"],
        )
        self.speed_label.pack(anchor="w")

    def create_settings_panel(self, parent):
        inner = ctk.CTkFrame(parent, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=24, pady=24)

        ctk.CTkLabel(
            inner,
            text="Thiết lập cắt",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=self.colors["text"],
        ).pack(anchor="w")

        ctk.CTkLabel(
            inner,
            text="Nhập khoảng trang cần xuất ra file mới.",
            font=ctk.CTkFont(size=12),
            text_color=self.colors["muted"],
            wraplength=260,
            justify="left",
        ).pack(anchor="w", pady=(6, 24))

        self.start_entry = self.create_labeled_entry(inner, "Trang bắt đầu", "1")
        self.start_entry.insert(0, "1")

        self.end_entry = self.create_labeled_entry(inner, "Trang kết thúc", "10")

        self.range_hint_label = ctk.CTkLabel(
            inner,
            text="Chưa có file PDF",
            font=ctk.CTkFont(size=12),
            text_color=self.colors["muted_2"],
        )
        self.range_hint_label.pack(anchor="w", pady=(2, 24))

        self.cut_button = ctk.CTkButton(
            inner,
            text="Cắt PDF",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=52,
            fg_color=self.colors["blue"],
            hover_color=self.colors["blue_hover"],
            text_color="white",
            corner_radius=12,
            command=self.start_cutting,
        )
        self.cut_button.pack(fill="x")

        divider = ctk.CTkFrame(inner, height=1, fg_color=self.colors["border"])
        divider.pack(fill="x", pady=24)

        ctk.CTkLabel(
            inner,
            text="Kết quả",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=self.colors["text"],
        ).pack(anchor="w")

        self.result_label = ctk.CTkLabel(
            inner,
            text="File mới sẽ được lưu cùng thư mục với file gốc.",
            font=ctk.CTkFont(size=12),
            text_color=self.colors["muted"],
            wraplength=260,
            justify="left",
        )
        self.result_label.pack(anchor="w", pady=(7, 0))

        bottom_spacer = ctk.CTkFrame(inner, fg_color="transparent")
        bottom_spacer.pack(fill="both", expand=True)

        self.secondary_button = ctk.CTkButton(
            inner,
            text="Đổi file",
            font=ctk.CTkFont(size=13, weight="bold"),
            height=40,
            fg_color=self.colors["surface_3"],
            hover_color="#2d3a49",
            text_color=self.colors["text"],
            corner_radius=10,
            command=self.browse_file,
        )
        self.secondary_button.pack(fill="x")

    def create_labeled_entry(self, parent, label, placeholder):
        ctk.CTkLabel(
            parent,
            text=label,
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color=self.colors["text"],
        ).pack(anchor="w", pady=(0, 8))

        entry = ctk.CTkEntry(
            parent,
            height=46,
            placeholder_text=placeholder,
            font=ctk.CTkFont(size=15),
            fg_color="#0f172a",
            border_color=self.colors["border"],
            border_width=1,
            corner_radius=10,
        )
        entry.pack(fill="x", pady=(0, 18))
        return entry

    def create_status_bar(self, parent):
        status = ctk.CTkFrame(parent, height=54, fg_color=self.colors["surface"], corner_radius=0)
        status.pack(fill="x", side="bottom")
        status.pack_propagate(False)

        self.status_label = ctk.CTkLabel(
            status,
            text="Sẵn sàng. Chọn hoặc kéo thả file PDF để bắt đầu.",
            font=ctk.CTkFont(size=12),
            text_color="#bbf7d0",
        )
        self.status_label.pack(side="left", padx=32)

    def register_drop_target(self, widget):
        try:
            widget.drop_target_register(DND_FILES)
            widget.dnd_bind("<<Drop>>", self.on_drop)
        except Exception:
            pass

    def set_state(self, text, color="#bbf7d0", bg="#12362f"):
        self.header_state.configure(text=text, text_color=color, fg_color=bg)

    def on_drop(self, event):
        file_path = event.data
        if file_path.startswith("{") and file_path.endswith("}"):
            file_path = file_path[1:-1]

        if not file_path.lower().endswith(".pdf"):
            messagebox.showerror("Lỗi", "Chỉ hỗ trợ file PDF. Vui lòng chọn file .pdf")
            return

        self.process_file(file_path)

    def browse_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if file_path:
            self.process_file(file_path)

    def process_file(self, file_path):
        if self.is_loading:
            return

        self.current_file = file_path
        self.current_pdf_reader = None
        self.is_loading = True

        if not self.file_frame.winfo_ismapped():
            self.file_frame.pack(fill="x", pady=(18, 0))

        filename = os.path.basename(file_path)
        filesize = os.path.getsize(file_path) / (1024 * 1024)

        self.file_name_label.configure(text=filename)
        self.file_size_label.configure(text=f"{filesize:.2f} MB")
        self.page_count_label.configure(text="Đang đọc")
        self.range_hint_label.configure(text="Đang kiểm tra số trang...")
        self.result_label.configure(text="File mới sẽ được lưu cùng thư mục với file gốc.")

        self.progress_bar.set(0)
        self.speed_label.configure(text="Tốc độ: 0.0 MB/s", text_color=self.colors["muted_2"])
        self.progress_label.configure(text="Đang phân tích file PDF...")
        self.status_label.configure(text=f"Đang đọc: {filename}", text_color="#fde68a")
        self.set_state("Đang đọc", "#fde68a", "#3a2b12")

        threading.Thread(target=self.load_pdf_metadata, args=(file_path,), daemon=True).start()

    def load_pdf_metadata(self, file_path):
        try:
            file_size = os.path.getsize(file_path)
            start_time = time.time()

            for i in range(1, 101, 3):
                if not self.is_loading:
                    return

                elapsed = time.time() - start_time
                current_speed = (file_size / (1024 * 1024)) / (elapsed + 0.1)
                self.root.after(0, self.update_loading_progress, i / 100, current_speed)
                time.sleep(0.025)

            reader = PdfReader(file_path)
            total_pages = len(reader.pages)
            self.root.after(0, self.finish_loading, reader, total_pages)

        except Exception as error:
            self.root.after(
                0,
                lambda: messagebox.showerror("Lỗi tải file", f"Không thể đọc file PDF:\n{error}"),
            )
            self.root.after(0, self.reset_ui)

    def update_loading_progress(self, progress, speed):
        percent = int(progress * 100)
        self.progress_bar.set(progress)
        self.speed_label.configure(text=f"Tốc độ: {speed:.1f} MB/s", text_color="#7dd3fc")
        self.progress_label.configure(text=f"Đang phân tích file PDF... {percent}%")

    def finish_loading(self, reader, total_pages):
        self.current_pdf_reader = reader
        self.is_loading = False

        self.page_count_label.configure(text=f"{total_pages} trang")
        self.progress_bar.set(1.0)
        self.speed_label.configure(text="Tải hoàn tất", text_color="#86efac")
        self.progress_label.configure(text="File đã sẵn sàng để cắt")
        self.range_hint_label.configure(text=f"Khoảng hợp lệ: 1 đến {total_pages}")

        if not self.end_entry.get().strip():
            self.end_entry.insert(0, str(total_pages))

        filename = os.path.basename(self.current_file)
        self.status_label.configure(text=f"File đã tải: {filename}", text_color="#bbf7d0")
        self.set_state("Sẵn sàng", "#bbf7d0", "#12362f")

    def start_cutting(self):
        if not self.current_file:
            messagebox.showwarning("Chưa có file", "Vui lòng chọn hoặc kéo thả một file PDF trước.")
            return

        try:
            start_page = int(self.start_entry.get().strip())
            end_page = int(self.end_entry.get().strip())
        except ValueError:
            messagebox.showerror("Lỗi", "Vui lòng nhập số trang hợp lệ.")
            return

        if start_page < 1 or end_page < start_page:
            messagebox.showerror("Lỗi", "Số trang không hợp lệ.")
            return

        if not self.current_pdf_reader:
            messagebox.showwarning("Chưa sẵn sàng", "Đang tải file, vui lòng chờ.")
            return

        total_pages = len(self.current_pdf_reader.pages)
        if end_page > total_pages:
            messagebox.showerror("Lỗi", f"File chỉ có {total_pages} trang.")
            return

        self.cut_button.configure(text="Đang cắt...", state="disabled")
        self.status_label.configure(text="Đang cắt PDF...", text_color="#fde68a")
        self.set_state("Đang cắt", "#fde68a", "#3a2b12")

        threading.Thread(target=self.cut_pdf_thread, args=(start_page, end_page), daemon=True).start()

    def cut_pdf_thread(self, start_page, end_page):
        try:
            writer = PdfWriter()
            for page_index in range(start_page - 1, end_page):
                writer.add_page(self.current_pdf_reader.pages[page_index])

            base_name = os.path.splitext(os.path.basename(self.current_file))[0]
            output_path = os.path.join(
                os.path.dirname(self.current_file),
                f"{base_name}_cat_trang_{start_page}-{end_page}.pdf",
            )

            with open(output_path, "wb") as output_file:
                writer.write(output_file)

            self.root.after(0, self.finish_cutting, output_path)

        except Exception as error:
            self.root.after(
                0,
                lambda: messagebox.showerror("Lỗi cắt PDF", f"Không thể cắt file:\n{error}"),
            )
            self.root.after(0, self.reset_cut_button)

    def finish_cutting(self, output_path):
        self.cut_button.configure(text="Cắt PDF", state="normal")
        filename = os.path.basename(output_path)
        self.status_label.configure(text=f"Cắt thành công: {filename}", text_color="#bbf7d0")
        self.result_label.configure(text=f"Đã tạo: {filename}")
        self.set_state("Hoàn tất", "#bbf7d0", "#12362f")

        messagebox.showinfo(
            "Thành công",
            f"PDF đã được cắt thành công.\n\nTệp: {filename}\n\nVị trí: {output_path}",
        )

        output_folder = os.path.dirname(output_path)
        try:
            if sys.platform == "win32":
                os.startfile(output_folder)
            elif sys.platform == "darwin":
                subprocess.Popen(["open", "-R", output_path])
            else:
                subprocess.Popen(["xdg-open", output_folder])
        except Exception:
            messagebox.showwarning(
                "Lưu ý",
                f"Không thể mở thư mục tự động.\n\nVị trí file:\n{output_path}",
            )

    def reset_ui(self):
        self.is_loading = False
        self.file_frame.pack_forget()
        self.current_file = None
        self.current_pdf_reader = None
        self.status_label.configure(
            text="Sẵn sàng. Chọn hoặc kéo thả file PDF để bắt đầu.",
            text_color="#bbf7d0",
        )
        self.range_hint_label.configure(text="Chưa có file PDF")
        self.set_state("Sẵn sàng", "#bbf7d0", "#12362f")

    def reset_cut_button(self):
        self.cut_button.configure(text="Cắt PDF", state="normal")
        self.set_state("Sẵn sàng", "#bbf7d0", "#12362f")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = PDFCutterApp()
    app.run()
