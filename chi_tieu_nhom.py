"""Thống kê chi tiêu theo nhóm lồng nhau trên màn hình "Quản lý chi tiêu" của ví MoMo."""


def total_spending(items):
    """Tổng tiền của mọi giao dịch trong items (kể cả số âm hoàn tiền và nhóm con)."""
    total = 0
    for item in items:
        if type(item) == list:
            total += total_spending(item)
        else:
            total += item
    return total


def count_transactions(items):
    """Số giao dịch (số tiền) trong items, không đếm nhóm con."""
    count = 0
    for item in items:
        if type(item) == list:
            count += count_transactions(item)
        else:
            count += 1
    return count


def deepest_level(items):
    """Số cấp sâu nhất: list không có nhóm con là 1 cấp."""
    deepest = 1
    for item in items:
        if type(item) == list:
            level = deepest_level(item) + 1
            if level > deepest:
                deepest = level
    return deepest


def total_spending_loop(items):
    """Tổng tiền của mọi giao dịch bằng vòng lặp dùng ngăn xếp, không đệ quy."""
    total = 0
    stack = [items]
    while stack:
        current = stack.pop()
        for item in current:
            if type(item) == list:
                stack.append(item)
            else:
                total += item
    return total


if __name__ == "__main__":
    def make_nested(depth, value=1000):
        nested = [value]
        for _ in range(depth - 1):
            nested = [nested]
        return nested

    print("Bộ 1 - total_spending([120000, -20000]):", total_spending([120000, -20000]))
    print(
        "Bộ 2 - total_spending([120000, [45000, -45000], [[250000], -50000]]):",
        total_spending([120000, [45000, -45000], [[250000], -50000]]),
    )
    print("Bộ 3 - count_transactions([120000, []]):", count_transactions([120000, []]))
    print(
        "Bộ 4 - count_transactions([120000, [45000, [30000]]]):",
        count_transactions([120000, [45000, [30000]]]),
    )
    print("Bộ 5 - deepest_level([[[30000]], [45000]]):", deepest_level([[[30000]], [45000]]))
    print(
        "Bộ 6 - deepest_level([[[10000]], 20000, [30000, [40000, [50000]]], [60000]]):",
        deepest_level([[[10000]], 20000, [30000, [40000, [50000]]], [60000]]),
    )
    deep_5000 = make_nested(5000, 1000)
    print("Bộ 7 - total_spending_loop (5000 cấp):", total_spending_loop(deep_5000))
