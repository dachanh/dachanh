# Cách dùng bộ profile này

Đây là nội dung của **repo đặc biệt `dachanh/dachanh`** — GitHub lấy `README.md` của repo
trùng tên username và hiển thị ngay trên trang profile.

## Cấu trúc

README chỉ có **một ảnh duy nhất** ở đầu trang, phần còn lại là markdown thuần. Ảnh đó là
tấm "hero" gộp hết: tên, sơ đồ cụm k8s, bốn con số của năm, và lịch contribution.

Có hai phiên bản, GitHub tự chọn theo theme của người xem:

| file | dùng khi |
| :-- | :-- |
| `assets/hero-light.svg` | người xem để GitHub ở light theme — nền giấy ngà |
| `assets/hero-dark.svg` | dark theme — nền `#0D1117` trùng nền GitHub nên ảnh hoà vào trang |

Chuyển đổi bằng thẻ `<picture>` + `prefers-color-scheme` ở đầu `README.md`.

## Vẽ lại

```bash
python3 tools/art.py
```

| Muốn đổi | Sửa chỗ nào |
| :-- | :-- |
| Màu | `THEMES` đầu file — hai dict `light` và `dark`, khoá `paper`, `ink`, `accent`, `brass`, `muted`, `rule`, `pods`, `ramp` |
| Font | Hằng `SERIF` — giữ một họ chung ở cuối chuỗi làm dự phòng |
| Tên, dòng mô tả | Hàm `hero()`, phần `nameplate` |
| Sơ đồ cụm | Hàm `hero()`, phần `cluster topology` — toạ độ box, dây nối, mũi tên |
| Bốn con số | Danh sách `figures` (số repo đang gõ tay là `147`) |
| Số liệu năm | `tools/wrapped-2026.json`, script tự tính lại |

Chữ dùng họ font chung (`Georgia`, rồi `serif`) chứ không phải web font, vì GitHub phục vụ
ảnh qua proxy và proxy đó không tải font ngoài.

Lấy số liệu mới (cuối năm hoặc sang năm sau):

```bash
curl -s 'https://git-wrapped.com/api/github/wrapped?username=dachanh&year=2026' \
  -o tools/wrapped-2026.json
python3 tools/art.py
```

## Con rắn ăn contribution

`.github/workflows/snake.yml` vẫn chạy mỗi 12 tiếng và đẩy `github-snake.svg` sang nhánh
`output`, nhưng README không hiển thị nó. Muốn bật thì thêm dòng này vào cuối mục *About*:

```markdown
<img src="https://raw.githubusercontent.com/dachanh/dachanh/output/github-snake.svg" width="100%" alt="" />
```

Không dùng nữa thì xoá `.github/workflows/` và nhánh `output`.

## Còn phải tự điền

- Mục **Elsewhere** đang để sẵn LinkedIn / Email dạng comment. Cân nhắc kỹ trước khi
  đưa email thật lên trang public.
- Profile GitHub đang trống **name**, **bio**, **location** — nên điền ở
  [github.com/settings/profile](https://github.com/settings/profile), README không thay thế được.
- Repo rỗng (`kernel-drivers-qemu`, `LLM-playground`, `build-own-fundamental-db`) không được
  đưa vào mục *Selected work*. Khi nào có code thì thêm vào bảng.
