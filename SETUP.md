# Cách dùng bộ profile này

Đây là nội dung của **repo đặc biệt `dachanh/dachanh`** — GitHub lấy `README.md` của repo
trùng tên username và hiển thị ngay trên trang profile.

## Cấu trúc

Không còn gì ngoài `README.md`: markdown thuần, không ảnh, không workflow, không asset sinh
tự động. Repo này giờ không chạy gì cả — sửa README là xong, không phải đợi Actions.

Tên và avatar đã nằm sẵn trên trang profile do GitHub hiển thị, nên README không lặp lại —
cũng vì vậy mà nó mở đầu bằng một câu thường, không có heading `## About`.

## Còn phải tự điền

- Dòng **Lately** trong README là phần duy nhất phải sửa tay — nó đang nói về ba repo rỗng
  (`kernel-drivers-qemu`, `LLM-playground`, `build-own-fundamental-db`). Khi nào có code thật
  thì viết lại dòng đó, hoặc xoá đi.
- Mục **Elsewhere** đang để sẵn LinkedIn / Email dạng comment. Cân nhắc kỹ trước khi
  đưa email thật lên trang public.
- Profile GitHub đang trống **name**, **bio**, **location** — nên điền ở
  [github.com/settings/profile](https://github.com/settings/profile), README không thay thế
  được. Giờ README chỉ còn chữ, mấy trường đó càng gánh phần "nhận diện" nhiều hơn.

## Những thứ đã bỏ

Tất cả vẫn nằm trong lịch sử git, lấy lại được bất cứ lúc nào:

| đã bỏ | lấy lại |
| :-- | :-- |
| con Pokémon tiến hoá + `.github/workflows/plates.yml` + `assets/pokemon-*.svg` | `git checkout 2b39512 -- assets .github` |
| bảng *Selected work* (8 repo) | `git show 2b39512:README.md` |
| hero sơ đồ cụm k8s, `tools/art.py` | `git show ae32c25:tools/art.py` |

Con Pokémon do [**dachanh/git-pokemon**](https://github.com/dachanh/git-pokemon) vẽ. Repo
này chỉ gọi nó qua `uses:`, nên bỏ ở đây không ảnh hưởng gì tới dự án đó.

Bảng *Selected work* bỏ vì phải sửa tay mỗi lần có việc mới, mà phần lớn việc thật lại nằm
trong repo private nên bảng luôn kể sai câu chuyện. Repo công khai vẫn tự hiện ở mục
*Popular repositories*; ghim tay ở [github.com/dachanh](https://github.com/dachanh) thì
đúng việc hơn là viết lại markdown.

Workflow `snake.yml` cũ cũng đã xoá từ trước. Nhánh `output` vẫn còn, xoá được nếu muốn.
