# Script cài đặt Dependencies và tạo Executable
# Chạy với: powershell -ExecutionPolicy Bypass -File setup.ps1

Write-Host "========================================" -ForegroundColor Green
Write-Host "  PDF Cutter - Setup Executable" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

# Bước 1: Cài đặt PyInstaller nếu chưa có
Write-Host "[1/3] Kiểm tra PyInstaller..." -ForegroundColor Yellow
$pyinstaller = pip show pyinstaller 2>$null
if (-not $pyinstaller) {
    Write-Host "Cài đặt PyInstaller..." -ForegroundColor Cyan
    pip install pyinstaller
} else {
    Write-Host "✅ PyInstaller đã được cài đặt" -ForegroundColor Green
}

Write-Host ""
Write-Host "[2/3] Cài đặt dependencies khác..." -ForegroundColor Yellow
pip install customtkinter tkinterdnd2 pypdf

Write-Host ""
Write-Host "[3/3] Tạo Executable..." -ForegroundColor Yellow
python build_exe.py

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "✅ Cài đặt hoàn tất!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "📁 File Executable nằm tại: dist\PDF_Cutter.exe" -ForegroundColor Cyan
Write-Host "📌 Bạn có thể:" -ForegroundColor Cyan
Write-Host "   1. Sao chép file này vào Desktop" -ForegroundColor White
Write-Host "   2. Tạo Shortcut từ file này" -ForegroundColor White
Write-Host "   3. Click vào file để chạy ứng dụng" -ForegroundColor White
