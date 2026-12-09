import json
import os
import csv
from datetime import datetime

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
    date = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    record = {
        "type": r_type,
        "amount": amount,
        "category": category,
        "note": note,
        "date": date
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
        print(f"{i}. [{r['date']}] [{r['type']}] {r['category']} | {r['amount']}元 | {r['note']}")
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

def filter_by_month():
    """按月份筛选"""
    data = load_data()
    if not data:
        print("还没有记录")
        return
    
    month = input("输入月份(如 2024-01): ")
    filtered = [r for r in data if r['date'].startswith(month)]
    
    if not filtered:
        print("该月没有记录")
        return
    
    income = 0
    expense = 0
    for r in filtered:
        print(f"[{r['date']}] [{r['type']}] {r['category']} | {r['amount']}元 | {r['note']}")
        if r['type'] == "收入":
            income += r['amount']
        else:
            expense += r['amount']
    
    print(f"\n总收入: {income}元")
    print(f"总支出: {expense}元")
    print(f"结余: {income - expense}元")

def export_csv():
    """导出为 CSV"""
    data = load_data()
    if not data:
        print("还没有记录")
        return
    
    filename = "记账本_" + datetime.now().strftime("%Y%m%d") + ".csv"
    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["日期", "类型", "分类", "金额", "备注"])
        for r in data:
            writer.writerow([r['date'], r['type'], r['category'], r['amount'], r['note']])
    
    print(f"已导出到 {filename}")

def show_chart():
    """显示饼图"""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("需要先安装 matplotlib: pip install matplotlib")
        return
    
    # 设置中文字体和样式
    plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
    plt.rcParams['axes.unicode_minus'] = False
    
    data = load_data()
    if not data:
        print("还没有记录")
        return
    
    # 只统计支出
    stats = {}
    for r in data:
        if r['type'] == "支出":
            cat = r['category']
            stats[cat] = stats.get(cat, 0) + r['amount']
    
    if not stats:
        print("没有支出记录")
        return
    
    labels = list(stats.keys())
    sizes = list(stats.values())
    
    # 设置颜色
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FECA57', '#FF9FF3']
    
    plt.figure(figsize=(10, 8))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90, 
            colors=colors[:len(labels)], textprops={'fontsize': 14})
    plt.title("支出分类占比", fontsize=18, fontweight='bold')
    plt.axis('equal')
    plt.tight_layout()
    plt.show()

def main():
    while True:
        print("\n=== 记账本 ===")
        print("1. 添加记录")
        print("2. 查看记录")
        print("3. 删除记录")
        print("4. 统计")
        print("5. 按月筛选")
        print("6. 导出CSV")
        print("7. 显示图表")
        print("8. 退出")
        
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
            filter_by_month()
        elif choice == "6":
            export_csv()
        elif choice == "7":
            show_chart()
        elif choice == "8":
            break

if __name__ == "__main__":
    main()