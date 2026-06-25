#!/usr/bin/env python3
"""
加減乘除計算器
支援 +, -, *, / 四則運算
"""

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("錯誤：除數不能為零！")
    return x / y

def main():
    print("=" * 40)
    print("歡迎使用加減乘除計算器")
    print("=" * 40)
    print("支援的運算：+ (加), - (減), * (乘), / (除)")
    print("輸入 'q' 可隨時退出\n")

    while True:
        # 獲取用戶輸入
        user_input = input("請輸入運算式 (例如: 5 + 3): ").strip()
        
        if user_input.lower() == 'q':
            print("感謝使用，再見！")
            break
        
        if not user_input:
            continue
        
        # 解析運算式
        operators = ['+', '-', '*', '/']
        operator = None
        operator_pos = -1
        
        # 從後往前找運算符（避免負號問題）
        for op in operators:
            pos = user_input.rfind(op)
            if pos > 0:  # 確保不是開頭的負號
                if pos > operator_pos:
                    operator_pos = pos
                    operator = op
        
        if operator is None or operator_pos == -1:
            print("❌ 無效的輸入格式，請重新輸入。\n")
            continue
        
        try:
            # 分割數字和運算符
            num1_str = user_input[:operator_pos].strip()
            num2_str = user_input[operator_pos + 1:].strip()
            
            num1 = float(num1_str)
            num2 = float(num2_str)
            
            # 執行運算
            if operator == '+':
                result = add(num1, num2)
            elif operator == '-':
                result = subtract(num1, num2)
            elif operator == '*':
                result = multiply(num1, num2)
            elif operator == '/':
                result = divide(num1, num2)
            
            print(f"✅ 結果: {num1} {operator} {num2} = {result}\n")
            
        except ValueError as e:
            if "除數不能為零" in str(e):
                print(f"❌ {e}\n")
            else:
                print("❌ 無效的數字格式，請重新輸入。\n")
        except Exception as e:
            print(f"❌ 發生錯誤: {e}\n")

if __name__ == "__main__":
    main()
