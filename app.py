GIA_TRANG = 1400
TRANG_TOI_DA = 20
giay_con = 30
hang_doi = []

# Moi lenh in: {"ma_sv": ..., "so_trang": ...}


def gui_lenh_in(ma_sv, so_trang):
    if not isinstance(so_trang, int) or isinstance(so_trang, bool):
        return False

    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False

    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False
    hang_doi.append({
        "ma_sv": ma_sv,
        "so_trang": so_trang
    })

    return True

def xem_hang_doi():
    for i, lenh in enumerate(hang_doi, start=1):
        print("So thu tu:", i)
        print("Ma sinh vien:", lenh["ma_sv"])
        print("So trang:", lenh["so_trang"])
        print("--------------------")
def xem_hang_doi():
    tong_so_trang = 0

    for i, lenh in enumerate(hang_doi, start=1):
        print("So thu tu:", i)
        print("Ma sinh vien:", lenh["ma_sv"])
        print("So trang:", lenh["so_trang"])
        print("--------------------")

        tong_so_trang += lenh["so_trang"]

    if len(hang_doi) == 0:
        print("Hang doi dang trong.")

    print("Tong so trang dang cho:", tong_so_trang)

    return tong_so_trang


def in_tiep():
    global giay_con

    if len(hang_doi) == 0:
        return -1

    lenh = hang_doi[0]
    so_trang = lenh["so_trang"]

    if giay_con < so_trang:
        return -1
    tien_in = so_trang * GIA_TRANG

    hang_doi.pop(0)
    giay_con -= so_trang

    return tien_in


if __name__ == "__main__":
    print("Hàng đợi in phòng máy")