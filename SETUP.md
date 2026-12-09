# Cách dùng bộ profile này

Đây là nội dung của **repo đặc biệt `dachanh/dachanh`** — GitHub lấy `README.md` của repo
trùng tên username và hiển thị ngay trên trang profile.

## Phong cách

Cổ điển, giấy ngà, mực xanh rêu, điểm nhấn đồng thau. Toàn bộ hình là SVG do
`tools/art.py` sinh ra: chữ serif thật, nét hairline, không ảnh bitmap, mỗi file chỉ vài KB.

Chữ dùng họ font chung (`Georgia`, rồi `serif`) chứ không phải web font, vì GitHub phục vụ
ảnh qua proxy và proxy đó không tải font ngoài. Máy người xem có Georgia thì ra Georgia,
không có thì rơi về serif hệ thống — vẫn đúng tinh thần.

## Vẽ lại

```bash
python3 tools/art.py
```

| Muốn đổi | Sửa chỗ nào |
| :-- | :-- |
| Màu | Khối `palette` đầu file: `PAPER`, `INK`, `GREEN`, `BRASS`, `BURGUNDY`, `MUTED`, `RULE` |
| Font | Hằng `SERIF` — giữ một họ chung ở cuối chuỗi làm dự phòng |
| Chữ trên banner | Hàm `banner()` — tên, dòng mô tả, `EST. MMXVII` |
| Sơ đồ cụm | Hàm `cluster()` — toạ độ box, dây nối, mũi tên |
| Tên các mục | Danh sách cuối hàm `main()` |
| Thanh % ngôn ngữ | `tools/wrapped-2026.json`, rồi chạy lại script |
| Số liệu thẻ năm | Cũng từ `wrapped-2026.json`, script tự tính lại |

Lấy số liệu mới (cuối năm hoặc sang năm sau):

```bash
curl -s 'https://git-wrapped.com/api/github/wrapped?username=dachanh&year=2026' \
  -o tools/wrapped-2026.json
python3 tools/art.py
```

Đổi năm thì sửa `&year=` và tên file trong `DATA` của `tools/art.py`.

## Con rắn ăn contribution

`.github/workflows/snake.yml` vẫn chạy mỗi 12 tiếng và đẩy `github-snake.svg` sang nhánh
`output`, nhưng **README hiện không hiển thị nó** — ảnh nền trong suốt nằm giữa các thẻ giấy ngà
trông lạc quẻ. Muốn bật lại thì thêm dòng này vào mục *The year*:

```markdown
<img src="https://raw.githubusercontent.com/dachanh/dachanh/output/github-snake.svg" width="100%" alt="" />
```

Màu con rắn đã chỉnh về đúng dải xanh rêu của bộ này. Không muốn dùng nữa thì xoá
`.github/workflows/` và nhánh `output`.

## Còn phải tự điền

- Mục **Elsewhere** trong `README.md` đang để sẵn LinkedIn / Email dạng comment.
  Cân nhắc kỹ trước khi đưa email thật lên trang public.
- Profile GitHub đang trống **name**, **bio**, **location** — nên điền ở
  [github.com/settings/profile](https://github.com/settings/profile), README không thay thế được.
- Repo rỗng (`kernel-drivers-qemu`, `LLM-playground`, `build-own-fundamental-db`) không được
  đưa vào mục *The lab*. Khi nào có code thì thêm vào bảng.
