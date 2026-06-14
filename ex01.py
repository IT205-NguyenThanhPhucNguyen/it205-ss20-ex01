def calculate_kda(kills, deaths, assists):
    """Tính toán chỉ số KDA."""
    if deaths == 0:
        raise ZeroDivisionError("Perfect Game")
    return (kills + assists) / deaths

def process_tournament_stats(player_records):
    """Xử lý và hiển thị bảng xếp hạng KDA."""
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player in player_records:
        name, kills_str, deaths_str, assists_str = player
        
        try:
            kills = int(kills_str)
            deaths = int(deaths_str)
            assists = int(assists_str)
            
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda:.1f}")
            
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            
    print("--- HOÀN TẤT ---")

# Dữ liệu
data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

process_tournament_stats(data)