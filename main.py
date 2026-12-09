import json
import os

DATA_FILE = "data.json"

def load_data():
    """读取数据"""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    """保存数据"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_record():
    """添加一笔账"""
    amount = float(input("金额: "))
    category = input("分类(餐饮/交通/娱乐/其他): ")
    note = input("备注: ")
    
    record = {
        "amount": amount,
        "category": category,
        "note": note
    }
    
    data = load_data()
    data.append(record)
    save_data(data)
    print("已保存！")

def show_records():
    """查看所有记录"""
    data = load_data()
    if not data:
        print("还没有记录")
        return
    
    total = 0
    for i, r in enumerate(data, 1):
        print(f"{i}. {r['category']} | {r['amount']}元 | {r['note']}")
        total += r['amount']
    print(f"\n总计: {total}元")

def main():
    while True:
        print("\n=== 记账本 ===")
        print("1. 添加记录")
        print("2. 查看记录")
        print("3. 退出")
        
        choice = input("选择: ")
        
        if choice == "1":
            add_record()
        elif choice == "2":
            show_records()
        elif choice == "3":
            break

if __name__ == "__main__":
    main()