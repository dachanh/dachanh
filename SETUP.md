# Cách dùng bộ profile này

Đây là nội dung cho **repo đặc biệt `dachanh/dachanh`** — GitHub lấy `README.md` của repo
trùng tên với username và hiển thị ngay trên trang profile.

## 1. Tạo repo và đẩy lên

Repo `dachanh/dachanh` **chưa tồn tại**. Tạo nó dưới dạng **public** (profile README chỉ
hiện khi repo public), tick sẵn ô "Add a README" cũng được, rồi:

```bash
cd ~/workspace/dachanh-profile
git init -b main
git add .
git commit -m "pixel profile"
git remote add origin git@github.com:dachanh/dachanh.git
git push -u origin main
```

Hoặc bằng `gh` (hiện máy này **chưa đăng nhập** — chạy `gh auth login` trước):

```bash
gh repo create dachanh/dachanh --public --source=. --remote=origin --push
```

## 2. Bật con rắn ăn contribution

`.github/workflows/snake.yml` sinh ảnh snake từ biểu đồ contribution và đẩy sang nhánh
`output`. Sau khi push lần đầu:

1. Vào **Settings → Actions → General → Workflow permissions** → chọn **Read and write permissions**.
2. Vào tab **Actions** → chạy tay workflow *generate contribution snake* một lần.
3. Ảnh trong README (`.../output/github-snake-dark.svg`) sẽ hiện sau khi job chạy xong.

Trước khi job chạy lần đầu, dòng ảnh đó sẽ bị vỡ — bình thường.

## 3. Vẽ lại asset pixel

Mọi SVG trong `assets/` được sinh ra từ `tools/pixel.py` (font pixel 5×7 tự vẽ bằng
`<rect>`, không phụ thuộc web font vì GitHub chặn font ngoài trong ảnh).

```bash
python3 tools/pixel.py
```

Sửa gì ở đâu:

| Muốn đổi | Sửa chỗ nào |
| :-- | :-- |
| Màu sắc | Khối `palette` đầu file (`PINK`, `CYAN`, `PURPLE`, `AMBER`, `ICE`) |
| Chữ trên banner | Hàm `banner()` — biến `t` và `sub` |
| Tên mục (ABOUT, STACK…) | Danh sách cuối hàm `main()` |
| Icon pixel của mục | `SPRITES` — mỗi sprite là lưới 7×7 bằng `0`/`1` |
| Sơ đồ cụm k8s | Hàm `cluster()` — box, dây nối và packet đều theo toạ độ lưới |
| Thanh % ngôn ngữ | `tools/wrapped-2026.json` → chạy lại script |
| Số liệu thẻ 2026 | Cũng từ `wrapped-2026.json`, tự tính lại |

Lấy số liệu mới (cuối năm hoặc sang năm sau):

```bash
curl -s 'https://git-wrapped.com/api/github/wrapped?username=dachanh&year=2026' \
  -o tools/wrapped-2026.json
python3 tools/pixel.py
```

## 4. Còn phải tự điền

- Phần **CONNECT** trong `README.md` đang để sẵn badge LinkedIn / Email dạng comment —
  bỏ comment và điền link nếu muốn. Cân nhắc kỹ trước khi để email thật lên trang public.
- Profile GitHub đang trống **name**, **bio**, **location** — nên điền ở
  [github.com/settings/profile](https://github.com/settings/profile), vì README không thay thế được chúng.
- Mấy repo đang rỗng (`kernel-drivers-qemu`, `LLM-playground`, `build-own-fundamental-db`)
  không được đưa vào mục LAB. Khi nào có code thì thêm vào bảng.

## 5. Mấy thứ phụ thuộc bên thứ ba

Ba thẻ thống kê trong mục STATS gọi sang `github-readme-stats.vercel.app` và
`streak-stats.demolab.com` (instance công cộng, chỉ đọc dữ liệu public, đôi khi bị rate limit
và hiện lỗi). Badge dùng `img.shields.io`, bộ đếm lượt xem dùng `komarev.com`.
Nếu không thích phụ thuộc ngoài thì xoá mục đó đi — phần pixel tự vẽ vẫn chạy độc lập.
