def calculate_bmi(weight, height):
    """
    Calculates Body Mass Index (BMI).
    Weight in kilograms (kg)
    Height in meters (m)
    """
    try:
        bmi = weight / (height ** 2)
        return bmi
    except ZeroDivisionError:
        return 0

def interpret_bmi(bmi):
    """
    Interprets the BMI value.
    """
    if bmi < 18.5:
        return "體重過輕 (Underweight)"
    elif bmi < 25:
        return "正常範圍 (Normal weight)"
    elif bmi < 30:
        return "過重 (Overweight)"
    else:
        return "肥胖 (Obesity)"

def main():
    print("歡迎使用 BMI 計算器")
    print("Welcome to BMI Calculator")

    try:
        weight = float(input("請輸入您的體重 (公斤) / Enter your weight (kg): "))
        height = float(input("請輸入您的身高 (公尺) / Enter your height (m): "))

        if weight <= 0 or height <= 0:
            print("體重和身高必須大於 0。/ Weight and height must be positive.")
            return

        bmi = calculate_bmi(weight, height)
        category = interpret_bmi(bmi)

        print(f"\n您的 BMI 是: {bmi:.2f}")
        print(f"判定結果: {category}")

    except ValueError:
        print("輸入無效，請輸入數字。/ Invalid input, please enter numbers.")

if __name__ == "__main__":
    main()
