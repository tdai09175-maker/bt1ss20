data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def tinh_toan(ds):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player in ds:
        name = player[0]
        kills = player[1]
        deaths = player[2]
        assists = player[3]

        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            if deaths == 0:
                print(f"{name}: KDA hoàn hảo (Perfect KDA)")
                continue

            kda = (kills + assists) / deaths
            print(f"{name}: {kda}")

        except ValueError:
            print(f"{name}: Dữ liệu API không hợp lệ")

tinh_toan(data)