quan_ly_tai_san = [
    {
    "ma" : "ST001",
    "ten_taisan" : "may_tinh",
    "nguoi_sudung" : "phong_congnghe",
    "gia_bandau" : 35000000, 
    "so_nam" : 5 , 
    "sonamthucte_dakhauhao" : 2 ,
    "giatri_conlai": 21000000,
    "trangthai" : "moi_mua",
             
    },
    {
    "ma" : "ST002",
    "ten_taisan" : "chuot",
    "nguoi_sudung" : "phong_quanly",
    "gia_bandau" : 36000000, 
    "so_nam" : 5 , 
    "sonamthucte_dakhauhao" : 2 ,
    "giatri_conlai": 25000000,
    "trangthai" : "het_khau_hao",
             
    },
    {
    "ma" : "ST003",
    "ten_taisan" : "dien_thoai",
    "nguoi_sudung" : "phong_kithuat",
    "gia_bandau" : 34000000, 
    "so_nam" : 5 , 
    "sonamthucte_dakhauhao" : 2 ,
    "giatri_conlai": 26000000,
    "trangthai" : "het_khau_hao",
             
    }
     
],

#case 1 : hiển thị tài sản
def hien_thi_tai_san():
    print("DANH SACH TAI SAN")
    print(
        f"{'Mã tài sản':<20} "
        f"{'tên tài sản':<20} "
        f"{'người sử dụng':<10} "
        f"{'nguyên giá':<20} "
        f"{'năm hữu ích':<20} "
        f"{'năm đã khấu hao':<20} "
        f"{'gia trị còn lại ':<20}"
        f"{'trạng thái ':<20}"
    )
    print("======================================================================================================================")
    for tai_san in  quan_ly_tai_san :
        print(
            f"{tai_san['ma']:<20} "
            f"{tai_san['ten_taisan']:<20} "
            f"{tai_san['nguoi_sudung']:<10} "
            f"{tai_san['gia_bandau']:<10} "
            f"{tai_san['so_nam']:<10} "
            f"{tai_san['sonamthucte_dakhauhao']:<15}"
            f"{tai_san['giatri_conlai']:<15}"
            f"{tai_san['trangthai']:<15}"
        )
    print("======================================================================================================================")    
    
    
#case 2:
def khaibao_taisan() :
    ma = input("nhập mã : ")
    ten = input("tên tài sản : ")
    nguoidung = (input("phòng ban sử dụng : "))
    nguyengia = (input(" nguyên giá : "))
    sonamhuuich = (input(" số năm hữu ích: "))
    namkhauhaobandau = (input(" số năm khấu hao ban đầu")) 
    
    tai_san = {
        "ma": ma,
        "ten": ten,
        "nguoidung":nguoidung ,
        "nguyengia":nguyengia ,
        "sonamhuuich":sonamhuuich ,
        "namkhauhaobandau":namkhauhaobandau ,
    }
    quan_ly_tai_san.append(tai_san)
    print("khai báo tài sản thành công")
 
def xoa_tai_san():
    ma = input("nhập id cần xóa: ")
    for tai_san in quan_ly_tai_san:
        if tai_san["ma"] == ma:
            xac_nhan = input("bạn có chắc chắn muốn xóa? (yes/no): ")
            if xac_nhan == "yes":
                quan_ly_tai_san.remove()
                print("Xoa thanh cong!")
            else:
                print("Da huy xoa.")
            return
    print("không tìm thấy tài sản.")   
    
#case 6 
def thongke_taisan() :

    moi_mua = 0
    on_dinh = 0
    khau_hao_nhanh = 0
    het_khau_hao = 0
    
    for tai_san in quan_ly_tai_san :
        if tai_san["xep_loai"] == "moi_mua":
            moi_mua += 1
        elif tai_san["xep_loai"] == "on_dinh":
             on_dinh+= 1
        elif tai_san["xep_loai"] == "khau_hao_nhanh ":
            khau_hao_nhanh += 1  
        else:
            het_khau_hao += 1
    print("\n===== THỐNG KÊ TRẠNG THÁI TÀI SẢN =====")
    print("moi_mua:",moi_mua )
    print("on_dinh:",on_dinh )
    print("khau_hao_nhanh :",khau_hao_nhanh )
    print("het_khau_hao:",het_khau_hao )
    
    
    


while True :
    print("""
          ======================QUAN LÝ TÀI SẢN =======================
          1.hiển thị danh sách tài sản 
          2.khai báo tài sản mới 
          3.cập nhật thời gian khấu hao
          4.xóa tài sản khỏi danh mục
          5.tìm kiếm tài sản
          6.thống kê trạng thái tài snar
          7.tính toán khấu hao tự động
          8.thoát chương trình
          
          ==============================================================
          
          
          """)
    choice = input("nhập chức năng cần tìm (1-8):")
    match choice :
        case "1":
            hien_thi_tai_san()
        case "2" :
            khaibao_taisan() 
        case "4" :
            xoa_tai_san()     
        case "6" :
            thongke_taisan()     
        case "8" :
            print("thoát chương trình")
            break
        case _:
            print("không hợp lệ , vui lòng nhập lại")    
    


  
  
  
  
  
  
  
  
  
  
  
  
  







  
    