"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""


from functools import lru_cache


def choose_count_v1(n, k):
    """Số cách chọn k ô khác nhau trong n ô (không kể thứ tự); k < 0 hoặc k > n thì 0."""
    # Ý tưởng: Đệ quy thuần theo công thức Pascal C(n, k) = C(n - 1, k - 1) + C(n - 1, k).
    # Độ phức tạp: Thời gian O(2^n) (cận trên), bộ nhớ phụ O(n) trên call stack.
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


@lru_cache(maxsize=None)
def _choose_cached(n, k):
    """Hàm đệ quy có ghi nhớ tính C(n, k) với 0 <= k <= n."""
    if k == 0 or k == n:
        return 1
    if k > n - k:
        k = n - k
    return _choose_cached(n - 1, k - 1) + _choose_cached(n - 1, k)


def choose_count_v2(n, k):
    """Cùng kết quả với choose_count_v1, cài theo giải pháp thứ hai."""
    # Ý tưởng: Đệ quy có ghi nhớ (@lru_cache) kết hợp tính chất đối xứng C(n, k) = C(n, n - k),
    # chỉ dùng phép cộng số nguyên lớn nên không sai số làm tròn và tránh tính lặp bài toán con.
    # Độ phức tạp: Thời gian O(n * k), bộ nhớ phụ O(n * k) (cache + độ sâu call stack tối đa n).
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    if k > n - k:
        k = n - k
    return _choose_cached(n, k)


@lru_cache(maxsize=None)
def prize_message(n, k):
    """Thông báo trên màn hình trò chơi, dùng giải pháp đã chọn."""
    # Ý tưởng: Kiểm tra điều kiện hợp lệ của trò chơi (n, k > 0 và k <= n), sau đó gọi choose_count_v2.
    # Độ phức tạp: Thời gian O(n * k), bộ nhớ phụ O(n * k).
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."
    ways = choose_count_v2(n, k)
    return f"Có {ways} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))