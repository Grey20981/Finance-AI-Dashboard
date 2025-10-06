# HƯỚNG DẪN ĐẨY DỰ ÁN LÊN GITHUB

## 🚀 Bước 1: Chuẩn bị Git

### Cài đặt Git (nếu chưa có)
Tải Git từ: https://git-scm.com/downloads

### Kiểm tra Git đã cài chưa:
```bash
git --version
```

---

## 📝 Bước 2: Khởi tạo Git trong dự án

```bash
# Di chuyển vào thư mục dự án
cd D:\Vinh

# Khởi tạo Git repository
git init

# Thêm tất cả file vào staging
git add .

# Commit lần đầu
git commit -m "Initial commit: Finance AI Dashboard"
```

---

## 🌐 Bước 3: Tạo Repository trên GitHub

### 3.1. Truy cập GitHub
- Đăng nhập: https://github.com/Grey20981
- Nhấn **New Repository** (nút xanh góc trên bên phải)

### 3.2. Cấu hình Repository
- **Repository name:** `Finance-AI-Dashboard`
- **Description:** `AI-powered financial market analysis system - Forex trading insights for beginners`
- **Public** (để mọi người xem được)
- **KHÔNG** chọn "Add README" (vì đã có sẵn)
- **KHÔNG** chọn ".gitignore" (vì đã có sẵn)
- **License:** MIT (hoặc để trống vì đã có LICENSE file)
- Nhấn **Create repository**

---

## 🔗 Bước 4: Kết nối Local với GitHub

```bash
# Thêm remote repository
git remote add origin https://github.com/Grey20981/Finance-AI-Dashboard.git

# Kiểm tra remote đã thêm chưa
git remote -v
```

---

## ⬆️ Bước 5: Đẩy code lên GitHub

```bash
# Đổi tên branch chính thành 'main'
git branch -M main

# Push code lên GitHub
git push -u origin main
```

**Lưu ý:** GitHub có thể yêu cầu đăng nhập. Nhập username và Personal Access Token (PAT).

### Tạo Personal Access Token (nếu cần):
1. GitHub → Settings → Developer settings
2. Personal access tokens → Tokens (classic)
3. Generate new token
4. Chọn quyền: `repo` (full control)
5. Copy token và dùng làm password khi push

---

## ✅ Bước 6: Kiểm tra trên GitHub

Truy cập: **https://github.com/Grey20981/Finance-AI-Dashboard**

Kiểm tra:
- ✅ Tất cả file đã được đẩy lên
- ✅ README.md hiển thị đẹp
- ✅ File cấu trúc đầy đủ

---

## 📋 Bước 7: Cập nhật sau này

```bash
# Khi có thay đổi code
git add .
git commit -m "Mô tả thay đổi"
git push origin main
```

---

## 🎨 Bước 8: Làm đẹp GitHub Repository (Tùy chọn)

### 8.1. Thêm Topics
- Vào repo → Settings → Topics
- Thêm: `ai`, `finance`, `forex`, `machine-learning`, `python`, `flask`, `ollama`, `trading`

### 8.2. Thêm About Section
- Vào repo → Nhấn ⚙️ bên cạnh "About"
- Description: `AI-powered financial market analysis system - Making forex trading accessible for beginners`
- Website: `http://localhost:5000` (hoặc link demo nếu có)
- Topics: Chọn các tag phù hợp

### 8.3. Tạo GitHub Pages (Demo online - Tùy chọn)
- Settings → Pages
- Source: Deploy from a branch
- Branch: `main` → folder: `/(root)`
- Save

---

## 🌟 Bước 9: Làm nổi bật dự án

### 9.1. Pin Repository
- Vào profile: https://github.com/Grey20981
- Customize your pins
- Chọn `Finance-AI-Dashboard`

### 9.2. Thêm Screenshot
- Chụp màn hình dashboard
- Lưu vào `screenshots/dashboard.png`
- Cập nhật README.md để hiển thị ảnh

```bash
# Thêm screenshot
git add screenshots/
git commit -m "Add dashboard screenshot"
git push origin main
```

---

## 🎯 Checklist trước khi push

- [ ] Đã xóa thông tin nhạy cảm (password, API keys)
- [ ] File `.gitignore` đã đúng
- [ ] `README.md` đầy đủ, rõ ràng
- [ ] `requirements.txt` có tất cả dependencies
- [ ] `LICENSE` file đã có
- [ ] Database password đã đổi thành `your_password` trong README
- [ ] Code đã test chạy thành công

---

## 🆘 Troubleshooting

### Lỗi: "Permission denied"
```bash
# Sử dụng SSH thay vì HTTPS
git remote set-url origin git@github.com:Grey20981/Finance-AI-Dashboard.git
```

### Lỗi: "fatal: not a git repository"
```bash
# Đảm bảo đang ở đúng thư mục
cd D:\Vinh
git init
```

### Lỗi: "remote origin already exists"
```bash
# Xóa remote cũ
git remote remove origin
# Thêm lại
git remote add origin https://github.com/Grey20981/Finance-AI-Dashboard.git
```

---

## ✨ Hoàn tất!

Repository của bạn đã sẵn sàng tại:
**🔗 https://github.com/Grey20981/Finance-AI-Dashboard**

Share link này để mọi người xem dự án của bạn! 🚀
