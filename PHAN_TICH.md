# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `choose_count_v1(n, k)` | `n` (`int`), `k` (`int`) | `int`: số tổ hợp $C(n, k)$ không kể thứ tự chọn. | - **Bẫy 1 (`k == 0` hoặc `k == n`, với $n \ge 0$):** trả về `1`.<br>- **Bẫy 2 (`k < 0` hoặc `k > n`):** trả về `0`.<br>- **Bẫy 4 (kết quả số nguyên lớn):** phép cộng số nguyên chính xác tuyệt đối, không qua số thực.<br>- **Bẫy 5 ($n = 40, k = 20$):** đúng về logic nhưng quá chậm ($O(2^n)$), không kịp trong 2 giây. |
| `choose_count_v2(n, k)` | `n` (`int`), `k` (`int`) | `int`: cùng giá trị tổ hợp $C(n, k)$ với `choose_count_v1(n, k)`. | - **Bẫy 1 (`k == 0` hoặc `k == n`):** trả về `1`.<br>- **Bẫy 2 (`k < 0` hoặc `k > n`):** trả về `0`.<br>- **Bẫy 4 ($n = 300, k = 150$, số 89 chữ số):** tính bằng số nguyên lớn của Python, không dùng phép chia số thực nên không sai số.<br>- **Bẫy 5 ($n = 40, k = 20$ và $n = 300, k = 150$):** độ sâu stack tối đa $300 < 1000$ và có cache nên chạy dưới `0,05 giây` (đạt yêu cầu `< 2 giây`). |
| `prize_message(n, k)` | `n` (`int`), `k` (`int`) | `str`: `"Có <số_cách> cách chọn <k> ô trong <n> ô."` (khi $0 < k \le n$). | - **Bẫy 1 (`n = 10, k = 10`):** `"Có 1 cách chọn 10 ô trong 10 ô."`<br>- **Bẫy 2 (`k > n`, với $n, k > 0$):** `"Không đủ ô: cần chọn <k> ô nhưng chỉ có <n> ô."`<br>- **Bẫy 3 (`n <= 0` hoặc `k <= 0`):** `"Dữ liệu trò chơi không hợp lệ."`<br>- **Bẫy 4 & Bẫy 5 (`(40, 20)`, `(60, 30)`, `(300, 150)`):** in chính xác số nguyên lớn trong `< 2 giây`, không `RecursionError`. |

## 2. Giải pháp 1

**Ý tưởng:**
Áp dụng trực tiếp công thức đệ quy Pascal: xét hộp thứ $n$, hoặc chọn nó (cần chọn tiếp $k - 1$ hộp trong $n - 1$ hộp còn lại), hoặc không chọn nó (chọn $k$ hộp trong $n - 1$ hộp còn lại), rồi cộng hai kết quả lại: $C(n, k) = C(n - 1, k - 1) + C(n - 1, k)$.

**Minh họa trên ví dụ ở mục 1 (`n = 5, k = 2`):**
* $C(5, 2) = C(4, 1) + C(4, 2)$
* $C(4, 1) = C(3, 0) + C(3, 1) = 1 + (C(2, 0) + C(2, 1)) = 1 + (1 + 2) = 4$
* $C(4, 2) = C(3, 1) + C(3, 2) = 3 + 3 = 6$
* Tổng hợp: $C(5, 2) = 4 + 6 = 10$ cách.

**Mã giả:**
```text
HÀM choose_count_v1(n, k):
    NẾU k < 0 HOẶC k > n:
        TRẢ VỀ 0
    NẾU k == 0 HOẶC k == n:
        TRẢ VỀ 1
    TRẢ VỀ choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


    Trường hợp cơ sở trả đúng chưa? Đúng: 
    khi $k < 0$ hoặc $k > n$ không thể chọn nên trả về 0; khi $k = 0$ (không chọn hộp nào) 
    hoặc $k = n$ (chọn tất cả) có đúng 1 cách nên trả về 1.Phần ghép từ kết quả nhỏ hơn đúng chưa? Đúng: 
    tập các cách chọn $k$ hộp trong $n$ hộp được chia thành 2 nhóm rời nhau 
    (có chứa hộp cuối và không chứa hộp cuối), nên tổng số cách bằng $C(n - 1, k - 1) + C(n - 1, k)$.
    Mỗi lần gọi có tiến về trường hợp cơ sở không? Có: ở cả hai nhánh đệ quy, tham số thứ nhất đều giảm đi 1 ($n \rightarrow n - 1$),
     còn hiệu $n - k$ giảm 1 ở nhánh phải và $k$ giảm 1 ở nhánh trái, nên chắc chắn chạm mốc $k = 0$ hoặc $k = n$.
     Độ sâu call stack lớn nhất: n tầng (tối đa n khung hàm đồng thời từ $(n, k)$ giảm dần $n$ về 1).