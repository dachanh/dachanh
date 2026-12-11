# Cách dùng bộ profile này

Đây là nội dung của **repo đặc biệt `dachanh/dachanh`** — GitHub lấy `README.md` của repo
trùng tên username và hiển thị ngay trên trang profile.

## Cấu trúc

README có **một ảnh duy nhất** ở đầu trang, phần còn lại là markdown thuần. Repo này
không vẽ gì cả — ảnh đó do [git-pokemon](https://github.com/dachanh/git-pokemon) vẽ,
nên ở đây không còn thư mục `tools/`.

Hai phiên bản, GitHub tự chọn theo theme người xem, qua `<picture>` +
`prefers-color-scheme`:

| file | dùng khi |
| :-- | :-- |
| `assets/pokemon-paper.svg` | light theme — nền giấy ngà |
| `assets/pokemon-dark.svg` | dark theme — nền `#0D1117` trùng nền GitHub nên ảnh hoà vào trang |

Tên và avatar đã nằm sẵn trên trang profile do GitHub hiển thị, nên README không lặp lại.

## Con Pokémon tiến hoá

Tấm ảnh đó do [**dachanh/git-pokemon**](https://github.com/dachanh/git-pokemon) vẽ —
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

`.github/workflows/plates.yml` chạy 04:17 UTC mỗi ngày, vẽ lại rồi commit nếu có thay đổi.
Chạy tay ở tab **Actions** → *refresh the companion*.

Workflow cần quyền ghi: **Settings → Actions → General → Workflow permissions** →
*Read and write permissions*.

Workflow `snake.yml` cũ đã xoá vì README không dùng nữa. Nhánh `output` vẫn còn,
xoá được nếu muốn.

Tấm hero (sơ đồ cụm k8s) và `tools/art.py` đã bỏ. Nếu muốn lấy lại thì nó vẫn nằm
trong lịch sử git: `git show ae32c25:tools/art.py`.

## Còn phải tự điền

- Mục **Elsewhere** đang để sẵn LinkedIn / Email dạng comment. Cân nhắc kỹ trước khi
  đưa email thật lên trang public.
- Profile GitHub đang trống **name**, **bio**, **location** — nên điền ở
  [github.com/settings/profile](https://github.com/settings/profile), README không thay thế được.
- Dòng **Lately** trong README là phần duy nhất phải sửa tay — nó đang nói về ba repo rỗng
  (`kernel-drivers-qemu`, `LLM-playground`, `build-own-fundamental-db`). Khi nào có code thật
  thì viết lại dòng đó, hoặc xoá đi.

## Không còn bảng *Selected work*

README từng có bảng liệt kê 8 repo. Bỏ rồi: bảng đó phải sửa tay mỗi lần có việc mới, mà
phần lớn việc thật lại nằm trong repo private nên bảng luôn kể sai câu chuyện. Repo công
khai vẫn tự hiện ở mục *Popular repositories* và pinned repos trên trang profile — ghim
bằng tay ở [github.com/dachanh](https://github.com/dachanh) thì đúng việc hơn là viết lại
markdown. Muốn lấy lại bảng cũ: `git show 2b39512:README.md`.
