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
| `assets/pokemon-paper.svg` · `pokemon-dark.svg` | tấm Pokémon, do git-pokemon vẽ |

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
| Số liệu hero | Không có file tĩnh nào — `tools/ghdata.py` đọc thẳng lịch contribution công khai của GitHub |

Chữ dùng họ font chung (`Georgia`, rồi `serif`) chứ không phải web font, vì GitHub phục vụ
ảnh qua proxy và proxy đó không tải font ngoài.

## Con Pokémon tiến hoá

Tấm thứ hai do [**dachanh/git-pokemon**](https://github.com/dachanh/git-pokemon) vẽ —
dự án riêng, repo này chỉ gọi nó qua `uses:`. Cấu hình nằm trong
`.github/workflows/plates.yml`:

```yaml
- uses: dachanh/git-pokemon@v1
  with:
    species: charmander
    thresholds: "0 1200 3500"
    out: assets
```

Đổi `species` sang bất kỳ dòng nào trong 59 dòng có sẵn, hoặc tên một legendary
(`mewtwo`, `rayquaza`, `mew`...) — legendary thì hiện Ditto cho tới khi đủ 6.000
contribution. Thêm `ascend: "mega y"` để có thêm một giai đoạn Mega/Gigantamax.

`thresholds` đang đặt `0 1200 3500` thay vì đường cong mặc định `0 1300 4000`, để
ở mức 3.7k contribution hiện tại là đã Charizard. Bỏ dòng đó đi thì quay về mặc định
và sẽ là Charmeleon cho tới khi đủ 4.000.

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
