# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[1]

# Lấy tên sản phẩm
product_name = product_info[2]

# Đếm số lượng thông tin sản phẩm
product_length = product_info.length()

# Cập nhật giá bán
product_info[3] = 279000

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)

# 1. Phân tích lỗi

# Tuple product_info ban đầu có bao nhiêu phần tử?
# -> Có 4 phần tử

# Phần tử "SP001" đang nằm ở index nào?
# -> index = 0

# Vì sao dòng sau lấy sai mã sản phẩm?
# product_code = product_info[1]
# -> Vì "SP001" nằm ở index 0, còn index 1 là "Áo polo nam"

# Phần tử "Áo polo nam" đang nằm ở index nào?
# -> index = 1

# Vì sao dòng sau lấy sai tên sản phẩm?
# product_name = product_info[2]
# -> Vì "Áo polo nam" nằm ở index 1, còn index 2 là "Size L"

# Vì sao dòng sau gây lỗi?
# product_length = product_info.length()
# -> Vì tuple không có phương thức length()

# Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
# -> Dùng hàm len(product_info)

# Vì sao dòng sau không hợp lệ?
# product_info[3] = 279000
# -> Vì tuple là kiểu dữ liệu immutable (không thể thay đổi phần tử sau khi tạo)

# Tuple có cho phép sửa trực tiếp phần tử không?
# -> Không, tuple không cho phép sửa trực tiếp phần tử

# Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý như thế nào?
# -> Tạo một tuple mới với giá trị giá bán đã được cập nhật

# 2. Sửa lỗi
# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Cập nhật giá bán
product_info = (
    product_info[0],
    product_info[1],
    product_info[2],
    279000
)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)