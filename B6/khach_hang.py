
def above_average(customers):
    result = []
    additions = 0
    total = 0

    if len(customers) == 0:
        return [], 0

    for customer in customers:
        total += customer["spent"]
        additions += 1

    average = total / len(customers)

    for customer in customers:
        if customer["spent"] > average:
            result.append(customer["code"])

    return result, additions


if __name__ == "__main__":
    customers = [
        {"code": "KH01", "spent": 1000000},
        {"code": "KH02", "spent": 2000000},
        {"code": "KH03", "spent": 1500000},
        {"code": "KH04", "spent": 1500001},
    ]

    print("4 khách:", above_average(customers))

    same = [
        {"code": "KH05", "spent": 500000},
        {"code": "KH06", "spent": 500000}
    ]

    print("2 khách chi bằng nhau:", above_average(same))
    print("Chưa có khách:", above_average([]))

    for n in [100, 1000]:
        many = [
            {"code": f"KH{i}", "spent": i * 1000}
            for i in range(n)
        ]

        print(
            f"{n} khách:",
            above_average(many)[1],
            "lần cộng"
        )
