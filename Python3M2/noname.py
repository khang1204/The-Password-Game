def calculate_average(numbers):
    assert len(numbers) > 0,"Danh sach ko dc de trong"
    assert all(isinstance(num (int, float)) for num in numbers)
"Danh sach ph chua so"
    total = sum(numbers)
    average = total / len(numbers)
    return average

def main():
    raw = input("Nhap mot danh sach so, cach nhau bang dau phay:")
    numbers = [float(x) for x in raw.split(',')]
    result = calculate_average(numbers)
    print("Trung binh:", result)
main()