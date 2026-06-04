# 🚀 PDF Cutter - Hướng Dẫn Tạo Desktop Launcher

## 📋 Mục lục
1. [Cách 1: Batch File (Đơn giản)](#cách-1-batch-file-đơn-giản)
2. [Cách 2: Executable (Chuyên nghiệp)](#cách-2-executable-chuyên-nghiệp)
3. [Tạo Shortcut trên Desktop](#tạo-shortcut-trên-desktop)

---

## **Cách 1: Batch File (Đơn giản)** ⚡

File `run_app.bat` đã được tạo sẵn. Cách sử dụng:

### A. Chạy trực tiếp
1. Mở thư mục `cắt PDF`
2. Double-click vào file `run_app.bat`
3. Ứng dụng sẽ khởi động

### B. Tạo Shortcut trên Desktop (Cách nhanh nhất)
1. **Click chuột phải** vào `run_app.bat`
2. Chọn **"Send to" → "Desktop (create shortcut)"`
3. Xong! Giờ có icon trên Desktop, click để chạy

**Ưu điểm:** Đơn giản, không cần cài đặt gì thêm
**Nhược điểm:** Mở cửa sổ console khi chạy

---

## **Cách 2: Executable (Chuyên nghiệp)** 🎯

Tạo file `.exe` thực sự không cần Python để chạy.

### Bước 1: Chạy Setup Script
```powershell
# Mở PowerShell trong thư mục "cắt PDF"
powershell -ExecutionPolicy Bypass -File setup.ps1
```

Hoặc nếu setup.ps1 không hoạt động, chạy thủ công:
```powershell
pip install pyinstaller customtkinter tkinterdnd2 pypdf
python build_exe.py
```

### Bước 2: File Executable sẽ nằm tại
```
cắt PDF/dist/PDF_Cutter.exe
```

### Bước 3: Tạo Shortcut trên Desktop
1. **Click chuột phải** vào `PDF_Cutter.exe`
2. Chọn **"Send to" → "Desktop (create shortcut)"`
3. Hoặc kéo file vào Desktop với Shift+Alt giữ

**Ưu điểm:** 
- ✅ Không cần cài Python
- ✅ Chạy nhanh và chuyên nghiệp
- ✅ Không có cửa sổ console

**Nhược điểm:** Lần đầu cần cài PyInstaller

---

## **Tạo Shortcut trên Desktop** 🎨

### Phương pháp 1: Từ Context Menu (Cách nhanh nhất)
1. Click chuột phải vào file `.bat` hoặc `.exe`
2. Chọn **"Send to"** → **"Desktop (create shortcut)"`
3. Shortcut tự động xuất hiện trên Desktop

### Phương pháp 2: Tạo Shortcut Thủ Công
1. Click chuột phải trên Desktop → **"New"** → **"Shortcut"`
2. Dán đường dẫn:
   - **Cho Batch File:** `C:\Users\ginno\OneDrive\Desktop\cắt PDF\run_app.bat`
   - **Cho Executable:** `C:\Users\ginno\OneDrive\Desktop\cắt PDF\dist\PDF_Cutter.exe`
3. Đặt tên: `PDF Cutter`
4. Click "Finish"

### Phương pháp 3: Thêm Icon (Tùy chọn)
1. Click chuột phải vào Shortcut → **"Properties"`
2. Click **"Change Icon"`
3. Chọn icon hoặc dán đường dẫn đến file `.ico`

---

## 🔧 **Một số mẹo**

### Ẩn cửa sổ Console khi chạy Batch File
Sửa `run_app.bat`:
```batch
@echo off
start /B "" python main.py
exit
```

### Tạo Shortcut với tên tiếng Việt đẹp hơn
Khi tạo shortcut, đặt tên:
- ✂️ Cắt PDF Pro
- 📄 PDF Cutter
- 🔪 Công Cụ Cắt PDF

---

## ✅ **Troubleshooting**

**Q: Bấm vào mà không chạy gì?**
- Kiểm tra Python đã cài chưa: `python --version`
- Kiểm tra các dependency: `pip list | grep -E "customtkinter|pypdf"`

**Q: Executable tạo mà quá lớn?**
- Bình thường PyInstaller tạo file ~100-150MB (chứa Python runtime)

**Q: Muốn tạo Icon đẹp?**
- Dùng tool: https://convertio.co/png-ico/ để convert PNG → ICO
- Đặt file `app.ico` trong thư mục `cắt PDF` trước khi chạy `build_exe.py`

---

**Bạn chọn cách nào? 😊**
- **Cách 1 (Batch)** - Nhanh, dùng ngay: Dùng `run_app.bat`
- **Cách 2 (Exe)** - Đẹp, professional: Chạy `setup.ps1`
# PDF-File-Cutter-
