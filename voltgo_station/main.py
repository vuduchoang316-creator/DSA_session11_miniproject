"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def _doc_linked_queue(hang):
    """Lấy danh sách giá trị từ LinkedQueue theo thứ tự head -> tail."""
    ket_qua = []
    curr = hang.head
    while curr is not None:
        ket_qua.append(curr.value)
        curr = curr.next
    return ket_qua


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()

    print(MENU)

    while True:
        chon = input("Chọn chức năng (0-10): ").strip()

        if chon == "0":
            print("Tạm biệt!")
            print()
            break

        if chon == "1":
            bien_so_text = input("Nhập biển số: ")
            pin_text = input("Nhập mức pin (%): ")
            try:
                loai, bs = tram.xe_den(bien_so_text, pin_text)
                ten_hang = "hàng ưu tiên" if loai == "uu_tien" else "hàng thường"
                print(f"Đã xếp {bs} vào {ten_hang}.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif chon == "2":
            bs = tram.goi_xe()
            if bs is None:
                print("Không có xe nào đang chờ.")
            else:
                print(f"Mời xe {bs} vào trụ sạc.")

        elif chon == "3":
            bien_so_text = input("Nhập biển số: ")
            try:
                if tram.roi_hang(bien_so_text):
                    print(f"Xe {chuan_hoa_bien_so(bien_so_text)} đã rời hàng chờ.")
                else:
                    print("Xe không có trong hàng chờ.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif chon == "4":
            uu_tien = _doc_linked_queue(tram.hang_uu_tien)
            thuong = _doc_linked_queue(tram.hang_thuong)
            so_ut, so_th = tram.so_xe_cho()
            print(f"Ưu tiên ({so_ut}): {noi(uu_tien)}")
            print(f"Thường ({so_th}): {noi(thuong)}")
            print(f"Xe vừa gọi gần đây: {noi(list(tram.gan_day))}")

        elif chon == "5":
            bien_so_text = input("Nhập biển số: ")
            try:
                bs = chuan_hoa_bien_so(bien_so_text)
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif chon == "6":
            bien_so_text = input("Nhập biển số: ")
            try:
                bs = chuan_hoa_bien_so(bien_so_text)
                if lich.huy_lich(bs):
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print("Xe không có trong lịch sạc.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif chon == "7":
            bs = lich.hoan_tac()
            if bs is None:
                print("Không có thao tác để hoàn tác.")
            else:
                print(f"Đã hoàn tác thao tác của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

        elif chon == "8":
            bs = lich.lam_lai()
            if bs is None:
                print("Không có thao tác để làm lại.")
            else:
                print(f"Đã làm lại thao tác của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

        elif chon == "9":
            kwh_text = input("Nhập số kWh: ")
            try:
                if isinstance(kwh_text, bool):
                    raise ValueError("Số kWh phải là số nguyên >= 0")
                kwh = int(kwh_text)
                if kwh < 0:
                    raise ValueError("Số kWh phải là số nguyên >= 0")
                tong = tien_sac(kwh)
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tong)}")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif chon == "10":
            cac_n = [100, 500, 1000]
            ket_qua = do_goi_het(cac_n)
            print("n | list (ms) | LinkedQueue (ms) | deque (ms)")
            for n, ms_list, ms_linked, ms_deque in ket_qua:
                print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

        print()


if __name__ == "__main__":
    main()
