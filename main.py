import json
import os

DATA_FILE = "data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_record():
    """添加一笔账"""
    r_type = input("类型(收入/支出): ")
    amount = float(input("金额: "))
    category = input("分类(餐饮/交通/娱乐/工资/其他): ")
    note = input("备注: ")
    
    record = {
        "type": r_type,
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
    
    income = 0
    expense = 0
    for i, r in enumerate(data, 1):
        print(f"{i}. [{r['type']}] {r['category']} | {r['amount']}元 | {r['note']}")
        if r['type'] == "收入":
            income += r['amount']
        else:
            expense += r['amount']
    
    print(f"\n总收入: {income}元")
    print(f"总支出: {expense}元")
    print(f"结余: {income - expense}元")

def delete_record():
    """删除一条记录"""
    data = load_data()
    if not data:
        print("还没有记录")
        return
    
    show_records()
    index = int(input("要删除第几条? ")) - 1
    
    if 0 <= index < len(data):
        removed = data.pop(index)
        save_data(data)
        print(f"已删除: {removed['category']} | {removed['amount']}元")
    else:
        print("序号不对")

def show_stats():
    """按分类统计"""
    data = load_data()
    if not data:
        print("还没有记录")
        return
    
    stats = {}
    for r in data:
        cat = r['category']
        stats[cat] = stats.get(cat, 0) + r['amount']
    
    print("\n=== 分类统计 ===")
    for cat, total in stats.items():
        print(f"{cat}: {total}元")

def main():
    while True:
        print("\n=== 记账本 ===")
        print("1. 添加记录")
        print("2. 查看记录")
        print("3. 删除记录")
        print("4. 统计")
        print("5. 退出")
        
        choice = input("选择: ")
        
        if choice == "1":
            add_record()
        elif choice == "2":
            show_records()
        elif choice == "3":
            delete_record()
        elif choice == "4":
            show_stats()
        elif choice == "5":
            break

if __name__ == "__main__":
    main()