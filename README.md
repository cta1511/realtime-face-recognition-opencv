# Realtime Face Recognition with OpenCV

Đồ án nhận diện khuôn mặt thời gian thực bằng webcam, sử dụng Python, OpenCV và thư viện `face_recognition`. Chương trình đọc hình ảnh từ camera, phát hiện khuôn mặt trong từng khung hình, so sánh với các khuôn mặt mẫu đã lưu và hiển thị tên người được nhận diện trực tiếp trên màn hình.

## Mục tiêu đồ án

- Xây dựng chương trình nhận diện khuôn mặt cơ bản theo thời gian thực.
- Sử dụng webcam để lấy dữ liệu hình ảnh đầu vào.
- Nhận diện khuôn mặt dựa trên ảnh mẫu có sẵn.
- Hiển thị khung nhận diện và tên người tương ứng trên video.
- Minh họa cách ứng dụng thư viện `face_recognition` kết hợp với OpenCV trong bài toán thị giác máy tính.

## Chức năng chính

- Mở webcam mặc định của máy tính.
- Tải ảnh mẫu của các khuôn mặt đã biết.
- Trích xuất đặc trưng khuôn mặt từ ảnh mẫu.
- Phát hiện khuôn mặt trong khung hình webcam.
- So sánh khuôn mặt đang xuất hiện với dữ liệu mẫu.
- Gán nhãn `RONALDO`, `MESSI` hoặc `UNKNOWN`.
- Vẽ khung chữ nhật và tên nhận diện lên video.
- Nhấn phím `q` để thoát chương trình.

## Công nghệ sử dụng

- Python: ngôn ngữ lập trình chính.
- OpenCV (`opencv-python`): xử lý hình ảnh, đọc webcam và hiển thị video.
- face_recognition: phát hiện và mã hóa đặc trưng khuôn mặt.
- NumPy: xử lý mảng số và chọn kết quả so khớp tốt nhất.

## Cấu trúc thư mục

```text
.
├── GOAT.jpg           # Ảnh mẫu của Ronaldo
├── messi.jpg          # Ảnh mẫu của Messi
├── face_rec.py        # Chương trình nhận diện khuôn mặt
├── requirements.txt   # Danh sách thư viện cần cài đặt
├── .gitignore         # Các file/thư mục không đưa lên Git
└── README.md          # Tài liệu mô tả đồ án
```

## Cách hoạt động

1. Chương trình mở webcam bằng `cv2.VideoCapture(0)`.
2. Ảnh mẫu `GOAT.jpg` và `messi.jpg` được tải vào chương trình.
3. Thư viện `face_recognition` trích xuất vector đặc trưng cho từng khuôn mặt mẫu.
4. Mỗi khung hình từ webcam được thu nhỏ còn 1/4 kích thước để tăng tốc xử lý.
5. Chương trình phát hiện vị trí các khuôn mặt trong khung hình.
6. Với mỗi khuôn mặt tìm được, chương trình tạo vector đặc trưng và so sánh với dữ liệu mẫu.
7. Nếu khuôn mặt trùng với mẫu đã biết, chương trình hiển thị tên tương ứng.
8. Nếu không trùng với mẫu nào, chương trình hiển thị `UNKNOWN`.

## Yêu cầu hệ thống

- Python 3.9 trở lên.
- Webcam hoạt động bình thường.
- Hệ điều hành macOS, Windows hoặc Linux.
- Các công cụ build cần thiết để cài `dlib`, dependency nền của `face_recognition`.

Lưu ý: `face_recognition` phụ thuộc vào `dlib`, nên quá trình cài đặt có thể cần thêm CMake hoặc compiler tùy hệ điều hành.

## Cài đặt

Clone repository:

```bash
git clone https://github.com/cta1511/realtime-face-recognition-opencv.git
cd realtime-face-recognition-opencv
```

Tạo môi trường ảo:

```bash
python -m venv .venv
```

Kích hoạt môi trường ảo trên macOS/Linux:

```bash
source .venv/bin/activate
```

Kích hoạt môi trường ảo trên Windows:

```bash
.venv\Scripts\activate
```

Cài đặt thư viện:

```bash
pip install -r requirements.txt
```

## Chạy chương trình

```bash
python face_rec.py
```

Khi cửa sổ webcam mở lên:

- Đưa khuôn mặt vào vùng camera.
- Nếu khuôn mặt giống ảnh mẫu, tên sẽ được hiển thị bên dưới khung nhận diện.
- Nhấn `q` để thoát chương trình.

## Cách thêm khuôn mặt mới

1. Thêm ảnh khuôn mặt mới vào thư mục dự án, ví dụ `person.jpg`.
2. Trong `face_rec.py`, tải ảnh mới:

```python
person_image = face_recognition.load_image_file("person.jpg")
person_face_encoding = face_recognition.face_encodings(person_image)[0]
```

3. Thêm vector đặc trưng vào `known_face_encodings`:

```python
known_face_encodings = [
    ronaldo_face_encoding,
    si_face_encoding,
    person_face_encoding,
]
```

4. Thêm tên tương ứng vào `known_face_names`:

```python
known_face_names = [
    "RONALDO",
    "MESSI",
    "PERSON",
]
```

## Một số lỗi thường gặp

### Không mở được camera

Nguyên nhân có thể là webcam đang bị ứng dụng khác sử dụng hoặc hệ điều hành chưa cấp quyền camera cho terminal/IDE. Hãy kiểm tra quyền camera và đóng các ứng dụng đang dùng webcam.

### Cài `face_recognition` bị lỗi

Thường do thiếu dependency để build `dlib`. Hãy cài thêm CMake và compiler phù hợp với hệ điều hành, sau đó chạy lại:

```bash
pip install -r requirements.txt
```

### Không nhận diện được khuôn mặt

- Kiểm tra ảnh mẫu có rõ mặt và chỉ nên có một khuôn mặt chính.
- Đảm bảo ánh sáng webcam đủ tốt.
- Đưa mặt nhìn thẳng hơn về phía camera.
- Kiểm tra tên file ảnh trong code có đúng với tên file thật không.

## Hạn chế

- Dữ liệu mẫu hiện tại còn ít, chỉ gồm Ronaldo và Messi.
- Chương trình phụ thuộc vào chất lượng camera và ánh sáng.
- Chưa có giao diện quản lý danh sách khuôn mặt.
- Chưa lưu lịch sử nhận diện.
- Chưa tối ưu cho môi trường nhiều khuôn mặt hoặc camera độ phân giải cao.

## Hướng phát triển

- Cho phép thêm khuôn mặt mới qua giao diện hoặc file cấu hình.
- Lưu danh sách khuôn mặt vào thư mục riêng.
- Ghi log thời gian nhận diện.
- Thêm giao diện người dùng đơn giản.
- Tối ưu tốc độ xử lý cho nhiều người trong cùng khung hình.

## Contributor

- [cta1511](https://github.com/cta1511)

