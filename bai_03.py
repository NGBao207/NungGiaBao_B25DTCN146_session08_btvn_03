phone_number_sender = ""
phone_number_recipient = ""
note_delivery = ""
while True :
    print(" ")
    print("+========================================================+")
    print("|     HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS    |")
    print("+========================================================+")
    print("| 1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê       |")
    print("| 2. Chuẩn hóa mã đơn hàng                               |")
    print("| 3. Ẩn số điện thoại khách hàng                         |")
    print("| 4. Tìm kiếm và thay thế từ khóa trong ghi chú đơn hàng |")
    print("| 5. Thoát chương trình                                  |")
    print("+========================================================+")

    choice = (input("Mời bạn chọn chức năng (1-5): "))
        
    if not choice.isdigit() or int(choice) not in range(1,6):
        print("\nLựa chọn không hợp lệ. Vui lòng chọn lại!")
        continue

    choice = int(choice)

    if choice == 1:
    
        while True:
            sender_name = input("Tên người gửi: ")
            if sender_name.strip() == "":
                print("Không được bỏ trống")
            else:
                break

        while True :
            phone_number_sender = input("Số điện thoại người gửi: ")
            if phone_number_sender.strip() =="":
                print("Không được bỏ trống")
            elif not phone_number_sender.isdigit():
                print("Số điện thoại không hợp lệ!")
            elif len(phone_number_sender) != 10:
                print("Số điện thoại phải có đúng 10 ký tự")
            else:
                break

        while True:
            address_pickup = input("Địa chỉ lấy hàng: ")
            if address_pickup.strip() == "":
                print("Không được bỏ trống")
            else:
                break

        while True:
            recipient_name = input("Tên người nhận: ")
            if recipient_name.strip() == "":
                print("Không được bỏ trống")
            else:
                break

        while True:
            phone_number_recipient = input("Số điện thoại người nhận: ")
            if phone_number_recipient.strip() == "":
                print("Không được bỏ trống")
            elif not phone_number_recipient.isdigit():
                print("Số điện thoại không hợp lệ!")
            elif len(phone_number_recipient) != 10:
                print("Số điện thoại phải có đúng 10 ký tự")
            else:
                break

        while True:
            delivery_address = input("Địa chỉ giao hàng: ")
            if delivery_address.strip() == "":
                print("Không được bỏ trống")
            else:
                break

        while True:
            note_delivery = input("Ghi chú giao hàng: ")
            if note_delivery.strip() == "":
                print("Không được bỏ trống")
            else:
                break


        sender_name = sender_name.strip().title()
        recipient_name = recipient_name.strip().title()
        address_pickup = address_pickup.strip()
        delivery_address = delivery_address.strip()
        note_delivery = note_delivery.strip()


        print("\n=== BÁO CÁO THỐNG KÊ ===")
        print("Tên người gửi: ",sender_name)
        print("Tên người nhận: ",recipient_name)
        print("Địa chỉ lấy hàng: ",address_pickup)
        print("Địa chỉ giao hàng: ",delivery_address)
        print("Ghi chú: ",note_delivery)
        print("Độ dài ghi chú: ",len(note_delivery))
        print("Số lượng từ trong ghi chú: ",len(note_delivery.split()))
        print("Ghi chú giao hàng chữ thường: ",note_delivery.lower())
        print("Ghi chú giao hàng chữ hoa: ",note_delivery.upper())

    elif choice == 2:
        while True:
            order_code = input("Nhập mã đơn hàng: ")
            if order_code.strip() == "":
                print("Không được bỏ trống!")
            else:
                break
        
        order_code_new = order_code.strip().upper().replace(" ","-")

        print("\nMã đơn hàng ban đầu: ",order_code)
        print("Mã đơn hàng sau khi được chuẩn hóa: ","GRAB-"+order_code_new)

    elif choice == 3:
        if phone_number_sender.strip() != "":
            phone_number_sender_hide = phone_number_sender[:3] + "*" * 5 + phone_number_sender[-2:]
        else:
            phone_number_sender_hide = "Chưa có dữ liệu"

        if phone_number_recipient.strip() != "":
            phone_number_recipient_hide = phone_number_recipient[:3] + "*" * 5 + phone_number_recipient[-2:]
        else:
            phone_number_recipient_hide = "Chưa có dữ liệu"
            
        print("\nSố điện thoại người gửi: ",phone_number_sender_hide)
        print("Số điện thoại người nhận: ",phone_number_recipient_hide)

    elif choice == 4:
        key_find = input("Từ khóa cần tìm: ")
        key_replace = input("Từ khóa thay thế: ")

        if key_find not in note_delivery:
            print("Không tìm thấy từ khóa trong ghi chú")
        else:
            note_delivery_new = note_delivery.replace(key_find,key_replace)
            count_key_find = note_delivery.count(key_find)
            print("\nSố lần suất hiện của từ khóa: ",count_key_find)
            print("Ghi chú đơn hàng sau khi thay thế: ",note_delivery_new)

    elif choice == 5:
        print("Thoát chương trình")
        break