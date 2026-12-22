# Merry Christmas 🎄

Thiệp Giáng Sinh dạng web cho điện thoại: mở bằng mật khẩu, có nhạc, cảnh Noel, lời chúc và video.

## Tự tạo thiệp của bạn

1. Đăng nhập GitHub, bấm **Fork** để sao chép repo này.
2. Trong repo vừa sao chép, mở `index.html` và bấm biểu tượng **✏️ (Edit)**.
3. Tìm dòng `SỬA Ở ĐÂY` rồi thay nội dung trong dấu ngoặc kép:

| Dòng | Ý nghĩa |
| --- | --- |
| `TEN` | Tên người nhận (nên dưới 15 ký tự) |
| `KY_TEN` | Chữ ký của bạn |
| `PASS` | Mật khẩu, đúng 4 chữ số |
| `LOI_CHUC` | Các đoạn lời chúc |

4. Bấm **Commit changes**.
5. Vào **Settings → Pages**, chọn **Deploy from a branch → main → / (root) → Save**.
6. Đợi vài phút, thiệp ở địa chỉ `https://<tên-tài-khoản>.github.io/<tên-repo>/`

### Sửa lời chúc

Mỗi đoạn trong `LOI_CHUC` nằm trong dấu `"`, các đoạn cách nhau bằng dấu `,`. Bạn thêm hoặc bớt đoạn tùy ý:

```js
const LOI_CHUC=["Đoạn thứ nhất.","Đoạn thứ hai.","Đoạn thứ ba."];
```

Giữ nguyên các dấu `"`, `,`, `[ ]` và `;`. Xóa nhầm một dấu có thể làm trang không chạy.

## Thay video ở cuối

`noel.mp4` là video phát khi bấm **Ngắm Cảnh Noel**. Để thay, hãy chuẩn bị sẵn **một video hoàn chỉnh** (tự cắt, ghép, thêm chuyển cảnh theo ý bạn), đổi tên thành `noel.mp4`, rồi **Add file → Upload files → Commit changes** để đè file cũ.

Nên dùng video dọc, định dạng MP4 (H.264), dưới 25 MB. Video được tắt tiếng và tự lặp lại.

## Các file

- `index.html`: tấm thiệp
- `nhac.m4a`: nhạc nền
- `noel.mp4`: video cảnh Noel
- `tao_thiep.py` (không bắt buộc): tạo lại `index.html` bằng Python

## Lưu ý

- Mật khẩu chỉ để tạo bất ngờ, ai xem mã nguồn cũng đọc được. Đừng ghi thông tin riêng tư vào thiệp.
- Nhạc và video thuộc về tác giả gốc, chỉ nên dùng cho mục đích cá nhân.
