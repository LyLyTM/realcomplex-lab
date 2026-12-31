# realcomplex-lab

Kiểm toán số học chính xác (phân số `Fraction`, thư viện chuẩn thuần)
abstract arXiv:2612.48015 — *"Tight and unbounded separations between
real and complex quantum networks"* (Batle, Białecki, Rybotycki,
Tworzydło, Bednorz, nộp 30/12/2026). Repo này **không** chạy thí
nghiệm gốc; chỉ kiểm chứng những gì suy ra được — và không suy ra
được — từ các con số in trong abstract chính thức.

## Số liệu abstract in ra

- Mọi test hữu hạn dạng này (hai nguồn độc lập, quan sát viên trung
  tâm, hai quan sát viên ngoài, kết quả nhị phân) có tỉ lệ cực đại
  phức/thực **nghiêm ngặt dưới π/2 ≈ 1,5708**; hai dãy tiến tới cận
  này, một dãy dùng cài đặt Clifford tường minh.
- Test của Renou và cộng sự: cực đại thực **4√3**, phức **6√2**.
- Họ đo Pauli n-qubit: tỉ lệ tăng theo n từ **√(3/2)** tới **√2**.
- Thực nghiệm test hai qubit trên **8 qubit siêu dẫn**: sau một pilot
  lập kế hoạch, ba lần chạy cho **11,98 / 11,85 / 12,09** không hiệu
  chỉnh readout, không postselection; cả ba vượt cận thực
  **3√15 ≈ 11,62**.
- Lặp k lần với nguồn tươi và quan sát viên ngoài riêng mỗi lần: tỉ
  lệ chính xác **(√(3/2))^k** và **(2/√3)^k**, không bị chặn.

Abstract không in: số shot/lần chạy, sai số/CI của ba giá trị thực
nghiệm, kết quả pilot, cực đại phức của test hai qubit đã chạy, tốc
độ tiến tới π/2 theo số cài đặt, độ trung thực cổng/readout, số hạng
mục hạng (rank) tối thiểu bằng số cho từng n.

## Phát hiện chính

1. **Renou chỉ đạt 77,97% của cận π/2.** 6√2/(4√3) = √(3/2) ≈ 1,2247
   — chính xác bằng điểm bắt đầu của họ n-qubit. Họ n-qubit khi
   n → ∞ đạt √2 ≈ 1,4142, tức 90,03% của π/2, vẫn còn hệ số
   π/(2√2) ≈ 1,1107 phía trên; hai dãy tiến tới π/2 là cấu trúc khác
   và abstract không cho tốc độ hội tụ theo số cài đặt.
2. **Biên thực nghiệm nhỏ nhất là +0,2310 (+1,99%)** trên cận thực
   3√15 ≈ 11,6190; hai lần còn lại +0,3610 (+3,11%) và +0,4710
   (+4,05%). Làm tròn hai chữ số không xóa được biên: giá trị thật
   thấp nhất có thể 11,845 vẫn cao hơn cận 0,226.
3. **Độ tán giữa ba lần chạy cùng cỡ biên.** Range 0,24 lớn hơn biên
   nhỏ nhất 0,2310; SD mẫu 0,12014 nên biên nhỏ nhất chỉ bằng 1,92
   SD của chính độ tán giữa các lần chạy (n = 3). Không có số shot
   hay SE trong abstract nên ý nghĩa thống kê không kiểm chứng
   được: minh họa, biên 0,2310 cần SE ≤ 0,11788 để đạt hai phía 5%,
   ≤ 0,07702 cho 3 sigma.
4. **Pilot không báo cáo.** "After a planning pilot" — kết quả pilot
   không in, nên không loại trừ được việc pilot đã dùng để chọn cài
   đặt/tham số cho ba lần chạy chính; đây là khoảng trống phương
   pháp duy nhất nhìn thấy từ abstract, bên cạnh việc không hiệu
   chỉnh readout/postselection là điểm mạnh được nêu rõ.
5. **Không bị chặn phải trả giá tuyến tính.** (√(3/2))^k vượt π/2 ở
   k = 3, vượt 2 ở k = 4, vượt 10 ở k = 12; (2/√3)^k cần k = 4, 5,
   17 tương ứng (k = 3 mới đạt 1,5396 < π/2). Mỗi lần lặp cần nguồn
   tươi và quan sát viên ngoài riêng, nên tài nguyên tăng tuyến
   tính theo k trong khi tỉ lệ tăng mũ — abstract không hạch toán
   tài nguyên trên mỗi đơn vị tỉ lệ.

## Chạy

```bash
python3 benchmark.py
python3 -c "import test_realcomplex_lab as t; [getattr(t,n)() for n in dir(t) if n.startswith('test_')]"
```

13 test, thư viện chuẩn thuần.

## English summary

Exact-arithmetic audit (Fraction, stdlib only) of the arXiv:2612.48015
abstract. The Renou ratio 6√2/(4√3) = √(3/2) reaches only 77.97% of
the π/2 bound; the n-qubit family tops out at √2 (90.03%). The three
experimental runs exceed the real bound 3√15 by 1.99–4.05%, but their
range (0.24) exceeds the smallest margin (0.2310) and the abstract
reports no shot counts or standard errors, so statistical
significance cannot be verified from the abstract alone.
