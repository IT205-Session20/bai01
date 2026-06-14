data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills: str, deaths: str, assists: str) -> float:
    """
    Hàm đơn nhiệm xử lý ép kiểu và tính toán chỉ số KDA.
    Kích hoạt ValueError nếu chuỗi không phải là số.
    Kích hoạt ZeroDivisionError nếu số trận chết bằng 0.
    """
    int_kills = int(kills)
    int_deaths = int(deaths)
    int_assists = int(assists)
    return (int_kills + int_assists) / int_deaths

def main():
    print("BẢNG XẾP HẠNG KDA")
    for player in data:
        name = player[0]
        kills = player[1]
        deaths = player[2]
        assists = player[3]
        
        try:
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda:.1f}")
        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo (Perfect Game)!")
            continue
        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")
            continue

if __name__ == "__main__":
    main()