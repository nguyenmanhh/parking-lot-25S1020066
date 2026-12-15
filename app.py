PHI_MOI_GIO = 7000
SUC_CHUA = 3
GIA_CO_BAN = {"xe_may": 3000, "o_to": 20000}
bai_xe = [] # mỗi xe: {"bien_so": ..., "loai": ..., "gio_vao": ...}
def gui_xe(bien_so, loai, gio_vao):

    # Kiem tra bai xe da day chua
    if len(bai_xe) >= SUC_CHUA:
        return False

    # Kiem tra bien so xe da ton tai chua
    for xe in bai_xe:
        if xe["bien_so"] == bien_so:
            return False

    # Kiem tra loai xe hop le
    if loai not in GIA_CO_BAN:
        return False
def xem_bai_xe():
 pass
def lay_xe(bien_so, gio_ra):
 pass
if __name__ == "__main__":
 print("Quản lý nhà gửi xe")