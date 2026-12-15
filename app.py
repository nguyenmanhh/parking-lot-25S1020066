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
    
    # Kiem tra gio vao
    if not isinstance(gio_vao, int) or not 0 <= gio_vao <= 23:
        return False

    # Tao thong tin xe moi
    xe_moi = {
        "bien_so": bien_so,
        "loai": loai,
        "gio_vao": gio_vao
    }

    # Them xe vao bai
    bai_xe.append(xe_moi)

    return True
def xem_bai_xe():

    for xe in bai_xe:
        print("Bien so:", xe["bien_so"])
        print("Loai xe:", xe["loai"])
        print("Gio vao:", xe["gio_vao"])
        print("-------------------")
    cho_con_trong = SUC_CHUA - len(bai_xe)

    print("So cho con trong:", cho_con_trong)

    return cho_con_trong
def lay_xe(bien_so, gio_ra):

    for xe in bai_xe:

        if xe["bien_so"] == bien_so:

            gio_vao = xe["gio_vao"]

            if not isinstance(gio_ra, int) or not 0 <= gio_ra <= 23:
                return -1

            if gio_ra < gio_vao:
                return -1
            so_gio = gio_ra - gio_vao

            gio_them = max(0, so_gio - 2)

            tien = GIA_CO_BAN[xe["loai"]] + gio_them * PHI_MOI_GIO

            bai_xe.remove(xe)

            return tien

    return -1
if __name__ == "__main__":
 print("Quản lý nhà gửi xe")