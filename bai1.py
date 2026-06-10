"""

1. Tại sao xuất hiện lỗi ZeroDivisionError: division by zero?
- Trong Python, phép chia cho 0 không hợp lệ nên phát sinh ngoại lệ: ZeroDivisionError: division by zero
- Do chương trình không sử dụng try-except để xử lý ngoại lệ nên toàn bộ hệ thống bị dừng ngay tại đây.
- Các tuyển thủ phía sau sẽ không được xử lý.

2. Nếu xóa ShowMaker thì Chovy sẽ gặp lỗi gì?
Dữ liệu của Chovy:
    ("Chovy", "12", "ba", "5")
Khi chương trình thực hiện:
    int("ba")
Python không thể chuyển chuỗi "ba" thành số nguyên nên phát sinh ngoại lệ:
    ValueError: invalid literal for int() with base 10: 'ba'

Nguyên nhân:
- Hàm int() chỉ chuyển đổi được chuỗi chứa số.
- "ba" là chữ nên không thể ép kiểu sang int.

3. Đánh giá tên biến theo Clean Code
Lợi ích:
- Dễ đọc.
- Dễ bảo trì.
- Người khác nhìn vào hiểu ngay ý nghĩa.
- Giảm thời gian review code.


4. Lợi ích của việc tách hàm calculate_kda()
Theo nguyên tắc DRY 
- Công thức tính KDA chỉ viết một lần.
- Dễ tái sử dụng ở nhiều nơi.
- Dễ kiểm thử.
- Dễ bảo trì khi thay đổi công thức.
- Tách biệt phần tính toán và phần hiển thị.

"""

player_data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def process_player_stats(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player in player_stats:
        name = player[0]
        kills = player[1]
        deaths = player[2]
        assists = player[3]
        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            continue

    print("--- HOÀN TẤT ---")
process_player_stats(player_data)