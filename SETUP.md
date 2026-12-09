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
| `assets/pokemon-*.svg` | tấm Pokémon tiến hoá, cũng hai phiên bản |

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
| Số liệu | Không có file tĩnh nào — `tools/ghdata.py` đọc thẳng lịch contribution công khai của GitHub |

Chữ dùng họ font chung (`Georgia`, rồi `serif`) chứ không phải web font, vì GitHub phục vụ
ảnh qua proxy và proxy đó không tải font ngoài.

## Con Pokémon tiến hoá

`tools/pokemon.py` vẽ tấm thứ hai: Pokémon tiến hoá theo số contribution thật.

Dòng tiến hoá nằm ở đầu file, đổi là xong:

```python
EVOLUTION_LINE = [
    (81,  "Magnemite", "ELECTRIC / STEEL", 0),
    (82,  "Magneton",  "ELECTRIC / STEEL", 1500),
    (462, "Magnezone", "ELECTRIC / STEEL", 4000),
]
```

Bốn giá trị: **ID Pokédex quốc gia**, tên hiển thị, hệ, và **số contribution cần để đạt
giai đoạn đó**. Thêm bớt bao nhiêu giai đoạn cũng được, script tự tính theo độ dài list.
Vài dòng khác: Charmander 4 / 5 / 6, Bulbasaur 1 / 2 / 3, Dratini 147 / 148 / 149,
Larvitar 246 / 247 / 248.

**Shiny** tính deterministic từ GitHub ID của bạn: cứ 10 contribution là một lượt quay,
tỉ lệ 1/8192 mỗi lượt, giống luật trong game. Ra rồi thì cố định mãi, không đổi theo ngày.
Hiện ở 3.717 contribution là 372 lượt quay. Muốn dễ hơn thì giảm `SHINY_ODDS`.

> **Về bản quyền:** sprite lấy từ kho [PokeAPI/sprites](https://github.com/PokeAPI/sprites),
> và đó là tài sản của Nintendo / Game Freak — bạn đã biết và chấp nhận khi chọn hướng này.
> Script nhúng thẳng PNG dưới dạng base64 vào SVG (GitHub chặn ảnh tải tài nguyên ngoài),
> nên repo public của bạn có chứa sprite đó. Nếu sau này muốn gỡ, thay `EVOLUTION_LINE`
> bằng hình tự vẽ là đủ, phần còn lại không phải sửa.

## Tự cập nhật

`.github/workflows/plates.yml` chạy 04:17 UTC mỗi ngày (và khi bạn sửa `tools/`), vẽ lại
cả hai tấm rồi commit nếu có thay đổi. Chạy tay ở tab **Actions** → *refresh profile plates*.

Workflow cần quyền ghi: **Settings → Actions → General → Workflow permissions** →
*Read and write permissions*.

Workflow `snake.yml` cũ đã xoá vì README không dùng nữa. Nhánh `output` vẫn còn,
xoá được nếu muốn.

## Còn phải tự điền

- Mục **Elsewhere** đang để sẵn LinkedIn / Email dạng comment. Cân nhắc kỹ trước khi
  đưa email thật lên trang public.
- Profile GitHub đang trống **name**, **bio**, **location** — nên điền ở
  [github.com/settings/profile](https://github.com/settings/profile), README không thay thế được.
- Repo rỗng (`kernel-drivers-qemu`, `LLM-playground`, `build-own-fundamental-db`) không được
  đưa vào mục *Selected work*. Khi nào có code thì thêm vào bảng.
