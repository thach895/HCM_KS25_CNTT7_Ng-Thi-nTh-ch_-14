class RestaurantBill:
    def __init__(self,id,customer_name,table_number,food_amount,vat_rate,service_fee,discount):
        self.id=id
        self.customer_name=customer_name
        self.table_number=table_number
        self.food_amount=food_amount
        self.vat_rate=vat_rate
        self.service_fee=service_fee
        self.discount=discount
        self.total_bill=0
        self.bill_type=""

        self.calculate_total_bill()
        self.classsify_bill()

    
    def calculate_total_bill(self):
        self.total_bill=self.food_amount+(self.food_amount*self.vat_rate/100)+self.service_fee-self.discount
    def classsify_bill(self):
        if self.total_bill >=5000000:
            self.bill_type="VIP"
        elif self.total_bill >=2000000:
            self.bill_type="Lớn"
        elif self.total_bill >=500000:
            self.bill_type="Trung bình"
        else:
            self.bill_type="Nhỏ"
class RestaurantBillManager:
    def __init__(self):
        self.bills=[]

    def find_id(self,bill_id):
        for bill in self.bills:
            if bill.id == bill_id:
                return  bill
        return None

    def add_bill(self):
        bill_id=input("Nhập mã hóa đơn:")

        if not bill_id:
            print("Mã hóa đơn không được rỗng")
            return
        if self.find_id(bill_id):
            print("Mã hóa đơn đã tồn tại")
        
        customer_name=input("Nhập tên khách hàng:")

        if not customer_name:
            print("Tên khách hàng không được để trống")
            return
        
        table_amount=int(input("Nhập số bàn:"))

        if not table_amount:
            print("Số bàn không được rỗng")
            return
        
        food_price=int(input("Nhập giá món ăn:"))

        if food_price <0:
            print("Tiền món ăn không được âm")
            return
        vat_rate=int(input("Nhập tỉ lệ vat:"))
        
        if vat_rate <0 or vat_rate>100:
            print("Tỷ lệ vat từ 0-100")
            return
        
        service_fee=int(input("Nhập phí dịch vụ:"))

        if service_fee<0:
            print("Không được âm")
            return
        
        discount=int(input("Nhập giảm giá:"))

        if discount<0:
            print("Không được âm")
            return
        bill=RestaurantBill(
            bill_id,
            customer_name,
            table_amount,
            food_price,
            vat_rate,
            service_fee,
            discount
        )

        self.bills.append(bill)
        print("Thêm thành công")
    
    def show_all(self):
        if not self.bills:
            print("Danh sách rỗng")
            return
        print(f"{'ID':<10}"
              f"{'Tên':<15}"
              f"{'Số bàn':<10}"
              f"{'Giá':<15}"
              f"{'Vat':<10}"
              f"{'Dịch vụ':<15}"
              f"{'Discount':<10}")
        for bill in self.bills:
            print(f"{bill.id:<10}"
                  f"{bill.customer_name:<15}"
                  f"{bill.table_number:<10}"
                  f"{bill.food_amount:<15}"
                  f"{bill.vat_rate:<10}"
                  f"{bill.service_fee:<15}"
                  f"{bill.discount:<10}")
    def update_bill(self):
        bill_id=input("Nhập mã hóa đơn:")
        if self.find_id(bill_id):
            print("Không có mã hóa đơn")
            return
        bill=self.find_id(bill_id)
        bill.id=input("Nhập lại id mới:")
        bill.customer_name=input("Nhập tên mới:")
        bill.table_number=input("Nhập số bàn:")
        bill.food_amount=input("Nhập giá:")
        bill.vat_rate=input("Nhập vat:")
        bill.service_fee=input("Nhập phí dịch vụ:")
        bill.discount=input("Nhập giảm giá:")
        
    def delete_bill(self):
        bill_id=input("Nhập mã hóa đơn:")
        if self.find_id(bill_id):
            print("Không có mã hóa đơn")
            return
        bill=self.find_id(bill_id)
        
        comfirm=input("Bạn có muốn xóa không (y/n):").strip().lower()

        if comfirm=="y":
            self.bills.remove(bill)
            print("Đã xóa thành công")
        elif comfirm=="n":
            print("Hủy xóa")
            return
        else:
            print("Không hợp lệ")
            return

def main():
    manager=RestaurantBillManager()
    while True:
            print("="*25+"Menu"+"="*25)
            print("1.Hiển thị danh sách")
            print("2.Thêm hóa đơn")
            print("3.Cập nhật hóa đơn")
            print("4.Xóa hóa đơn")
            print("5.Tìm kiếm hóa đơn")
            print("6.Thoát")
            choice=input("Nhập lựa chọn:")

            match choice:
                case "1":
                    manager.show_all()
                case "2":
                    manager.add_bill()
                case "3":
                    manager.update_bill()
                case "4":
                    manager.delete_bill()
                case "6":
                    break
                case _:
                    print("Lựa chọn không hợp lệ")
main()
