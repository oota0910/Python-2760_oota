# 3人分のデータ
people = [
    {"name": "田中", "gender": "m", "height": 172, "weight": 68, "age": 30},
    {"name": "佐藤", "gender": "f", "height": 160, "weight": 52, "age": 27},
    {"name": "鈴木", "gender": "m", "height": 180, "weight": 90, "age": 45},
]

print("=== 健康チェック結果 ===")

for p in people:
    name = p["name"]
    gender = p["gender"]
    height_cm = p["height"]
    weight = p["weight"]
    age = p["age"]

    # BMI計算（身長はmに変換）
    height_m = height_cm / 100
    bmi = weight / (height_m ** 2)

    # BMI判定
    if bmi < 18.5:
        judge = "低体重"
    elif bmi < 25:
        judge = "標準"
    else:
        judge = "肥満"

    # 基礎代謝量（性別で式が変わる）
    if gender == "m":
        bmr = 88.362 + 13.397 * weight + 4.799 * height_cm - 5.677 * age
    else:
        bmr = 447.593 + 9.247 * weight + 3.098 * height_cm - 4.330 * age

    # 表示（BMIは小数1位、BMRは整数）
    print(f"{name}さん: BMI {bmi:.1f}（{judge}） / 基礎代謝量 {bmr:.0f} kcal/日")