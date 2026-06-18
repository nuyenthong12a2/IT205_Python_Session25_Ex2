# Phân tích giải pháp
# 2 dấu gạch bên dưới trước tên biến __password,__plan giúp biến trở thành private , ngăn chặn việc truy cập từ bên ngoài và sửa đổi trực tiếp
# Sử dụng decorator @ property . hàm getter trả về chuỗi "*********" ẩn đi dữ liệu . thuộc tính plan cũng được bọc bởi @property nhưng không có setter, chỉ có thể đọc

# Instance Method : Các pt như là add_profile() hay là upgrade_plan() hoạt động như trên dữ liệu cụ thể của từng khách hàng
# Static Method : Decorator @staticmethod được dùng cho validate_email() . Một hàm tiện ích thuần túy . Không cần biết đến dữ liệu của bất kỳ đối tượng nào hay trạng thái của lớp nó chỉ là đ nhận đầu vào và trả ra kết quả


class NetflixAccount:

    platform_name = "Netflix"
    max_profiles = 5

  
    def __init__(self, email, password):
        self.email = email
        self.__plan = "Basic"
        self.profiles = []
        # Calling the setter during initialization to enforce validation
        self.password = password

  
    @property
    def password(self):
        """Getter: Masks the actual password when read."""
        return "********"

    @password.setter
    def password(self, new_password):
        """Setter: Validates password length before assignment."""
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self):
        """Getter: Read-only property to prevent external modification."""
        return self.__plan


    @staticmethod
    def validate_email(email):
        """Utility function to check basic email formatting."""
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        """Updates the global profile limit for all users."""
        cls.max_profiles = new_limit

   
    def add_profile(self, profile_name):
        """Adds a new profile to the account, respecting the class limit."""
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
        else:
            self.profiles.append(profile_name)
            print(f"Thêm thành công Profile: {profile_name}")

    def upgrade_plan(self, new_plan):
        """Safely updates the private __plan attribute."""
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan in valid_plans:
            self.__plan = new_plan
            print(f"Nâng cấp thành công. Gói cước hiện tại: {self.plan}")
        else:
            print("Tên gói cước không hợp lệ. Chỉ chấp nhận: Basic, Standard, Premium.")

    def display_info(self):
        """Displays account overview with masked sensitive data."""
        print(f"\n--- {NetflixAccount.platform_name} ACCOUNT INFO ---")
        print(f"Email: {self.email}")
        print(f"Password: {self.password}")
        print(f"Plan: {self.plan}")
        profile_list = ", ".join(self.profiles) if self.profiles else "Chưa có"
        print(
            f"Profiles ({len(self.profiles)}/{NetflixAccount.max_profiles}): {profile_list}"
        )


def main():
    current_account = None

    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát chương trình")
        print("===================================")
        choice = input("Chọn chức năng (1-6): ")

        if choice == "1":
            email = input("Nhập Email: ")
            if not NetflixAccount.validate_email(email):
                print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                continue

            password = input("Nhập Mật khẩu: ")
            try:
                current_account = NetflixAccount(email, password)
                print("Đăng ký tài khoản thành công!")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "2":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            else:
                current_account.display_info()

        elif choice == "3":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            else:
                profile_name = input("Nhập tên Profile mới: ")
                current_account.add_profile(profile_name)

        elif choice == "4":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            else:
                print("Các gói cước: Basic, Standard, Premium")
                new_plan = input("Nhập tên gói cước muốn nâng cấp: ")
                current_account.upgrade_plan(new_plan)

        elif choice == "5":
            try:
                new_limit = int(input("Nhập giới hạn Profile mới: "))
                if new_limit < 1:
                    print("Giới hạn phải là số dương lớn hơn 0.")
                    continue
                NetflixAccount.update_max_profiles(new_limit)
                print(
                    f"Đã cập nhật giới hạn Profile toàn hệ thống thành {NetflixAccount.max_profiles}"
                )
            except ValueError:
                print("Vui lòng nhập một con số hợp lệ.")

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng dịch vụ Netflix. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 6.")


if __name__ == "__main__":
    main()
