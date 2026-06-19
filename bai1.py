import re

class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number: str, account_name: str):
        self.__account_number = account_number
        self.__account_name = ""
        self.__balance = 0
        self.account_name = account_name

    @property
    def balance(self) -> int:
        return self.__balance

    @property
    def account_name(self) -> str:
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name: str):
        cleaned = new_name.strip()
        if cleaned == "":
            raise ValueError("Tên tài khoản không được để trống")
        self.__account_name = cleaned.upper()

    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        if not isinstance(account_number, str):
            return False
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee: int):
        if new_fee < 0:
            raise ValueError("Phí giao dịch không được âm")
        cls.transaction_fee = new_fee

    def deposit(self, amount: int) -> bool:
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        self.__balance += amount
        return True

    def withdraw(self, amount: int) -> bool:
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        fee = BankAccount.transaction_fee
        total_needed = amount + fee
        if self.__balance < total_needed:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return False
        self.__balance -= total_needed
        return True

    def display_info(self):
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,.0f} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,.0f} VND")


def print_menu():
    print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
    print("1. Mở tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Giao dịch Nạp / Rút tiền")
    print("4. Cập nhật Tên chủ tài khoản")
    print("5. Đổi phí giao dịch hệ thống")
    print("6. Thoát chương trình")
    print("==========================================")

def main():
    current_account = None
    while True:
        print_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        match choice:
            case "1":
                print("\n--- MỞ TÀI KHOẢN MỚI ---")
                while True:
                    acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
                    if BankAccount.validate_account_number(acc_num):
                        break
                    else:
                        print("Số tài khoản không hợp lệ!")
                        print("Số tài khoản phải gồm đúng 10 chữ số.")
                while True:
                    acc_name = input("Nhập tên chủ tài khoản: ").strip()
                    try:
                        if acc_name.strip() == "":
                            raise ValueError("Tên tài khoản không được để trống")
                        current_account = BankAccount(acc_num, acc_name)
                        break
                    except ValueError as e:
                        print(e)
                print("Mở tài khoản thành công!")
                print(f"Số tài khoản: {acc_num}")
                print(f"Tên chủ tài khoản: {current_account.account_name}")

            case "2":
                print("\n--- THÔNG TIN TÀI KHOẢN ---")
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    current_account.display_info()

            case "3":
                print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                    continue
                print("1. Nạp tiền")
                print("2. Rút tiền")
                sub_choice = input("Chọn loại giao dịch (1-2): ").strip()
                if sub_choice not in ("1", "2"):
                    print("Lựa chọn không hợp lệ!")
                    continue
                try:
                    amount = int(input("Nhập số tiền giao dịch: ").strip())
                except ValueError:
                    print("Số tiền phải là số nguyên.")
                    continue
                if sub_choice == "1":
                    success = current_account.deposit(amount)
                    if success:
                        print(f"Nạp tiền thành công: +{amount:,.0f} VND")
                        print(f"Số dư mới: {current_account.balance:,.0f} VND")
                else:
                    success = current_account.withdraw(amount)
                    if success:
                        fee = BankAccount.transaction_fee
                        print(f"Rút tiền thành công: -{amount:,.0f} VND")
                        print(f"Phí giao dịch: {fee:,.0f} VND")
                        print(f"Số dư mới: {current_account.balance:,.0f} VND")

            case "4":
                print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                    continue
                new_name = input("Nhập tên mới: ")
                try:
                    current_account.account_name = new_name
                    print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")
                except ValueError as e:
                    print(e)

            case "5":
                print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
                print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,.0f} VND")
                try:
                    new_fee = int(input("Nhập phí giao dịch mới: ").strip())
                    BankAccount.update_transaction_fee(new_fee)
                    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,.0f} VND")
                except ValueError as e:
                    print(e)
                    print(f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,.0f} VND")

            case "6":
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break

            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")


main()