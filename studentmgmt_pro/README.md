
# 📚 Student Management — Professional MVP

Một dự án mẫu gọn nhưng chuyên nghiệp, gồm:
- **Backend**: FastAPI + SQLAlchemy + SQLite + JWT (cấu trúc module/routers rõ ràng).
- **Frontend**: React 18 + Tailwind (CDN) — SPA nhẹ, không cần build.
- **Deploy**: `docker-compose` (Nginx phục vụ frontend, Uvicorn cho backend).

---

## 🚀 Chạy Nhanh

### Cách 1 — Python (local)
```bash
# Backend
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env  # có thể giữ mặc định
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
- Swagger: http://localhost:8000/docs  
- Tài khoản mặc định: **admin / admin123**

**Frontend**: mở file `frontend/index.html` bằng trình duyệt.

### Cách 2 — Docker Compose
```bash
cd deploy
docker compose up --build
```
- Frontend: http://localhost:5173  
- Backend:  http://localhost:8000/docs

---

## 🧭 Luồng thao tác đề xuất
1. Đăng nhập (`admin/admin123`).
2. Tạo **Lớp** → Tạo **Học sinh** (gán lớp).
3. **Điểm danh** theo ngày.
4. **Nhập điểm** theo môn & học kỳ (chống trùng HS–Môn–Kỳ).

---

## 🗂 Cấu trúc mã nguồn
```
studentmgmt_pro/
├─ backend/
│  ├─ app/
│  │  ├─ core/         (config, security/JWT)
│  │  ├─ db/           (database, models)
│  │  └─ routers/      (auth, classes, students, subjects, grades, attendance, parents, health)
│  ├─ main.py
│  ├─ requirements.txt
│  └─ .env.example
├─ frontend/
│  └─ index.html
└─ deploy/
   └─ docker-compose.yml
```

---

## ❓ Troubleshooting
- **CORS lỗi**: đổi `CORS_ORIGINS` trong `.env` hoặc tạm để `*` khi dev.
- **Không đăng nhập được**: đảm bảo backend chạy ở `http://localhost:8000`.
- **SQLite lock**: tránh chạy nhiều server backend trỏ cùng file db.

Chúc bạn dựng sản phẩm nhanh và gọn! ✨
