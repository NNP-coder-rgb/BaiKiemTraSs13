manage_parking = [
    {
        'id':1,
        'type': 'Xe may',
        'owner': 'Nguyen Van A'
    },
    {
        'id':2,
        'type': 'O to',
        'owner': 'Tran Van B'
    }
]

option = ''

while option != '5':
    print('====================================================')
    print('           QUAN LY BAI XE - SMART PARKING')
    print('====================================================')
    print('1. Thêm xe mới vào bãi')
    print('2. Hien thị danh sach xe trong bai')
    print('3. Tim kiem xe theo mã (id)')
    print('4. Xoa xe khoi bai (khi xe ra)')
    print('5. Thoat chương trinh')
    print('====================================================')

    option = input('Nhập vào lựa chọn của bạn(1-5): ')

    match option:
        case '1':
            print
            for item in manage_parking:
                id = item['id'] +1
            input_type = input('Nhập vào loại xe: ').strip().title()
            while input_type == "":
                print('Loại xe không được để trống!')
                input_type = input('Nhập vào loại xe: ').strip().title()
            
            input_owner = input('Nhập vào tên chủ xe: ').strip()
            while input_owner == "":
                print('Tên chủ xe không được để trống!')
                input_owner = input('Nhập vào tên chủ xe: ').strip()

            new_parking = {
                'id':id,
                'type': input_type,
                'owner': input_owner
            }

            manage_parking.append(new_parking)
            print('Đã Thêm thành công!')
        case '2':
            print()
            if manage_parking == []:
                print('Bãi xe hiện đang trống!')
            else:
                print(f'{'ID':<5} | {'Loại xe':<20} | {'Chủ xe'}')    
                for i, item in enumerate(manage_parking):
                    print(f'{item['id']:<5} | {item['type']:<20} | {item['owner']}' )
            print()
        case '3':
            print()
            found = False
            input_id = int(input('Nhập vào id bạn muốn tìm: '))
            for item in manage_parking:
                if input_id == item['id']:
                    print(f'ID: {item['id']:<5} | Type: {item['type']:<20} | Owner: {item['owner']}' )
                    found = True
                    break
            if not found:
                print(f'Không tìm thấy xe có id {input_id}')
            print()
        case '4':
            print()
            found = False
            input_id = int(input('Nhập vào id bạn muốn tìm: '))
            for item in manage_parking:
                if input_id == item['id']:
                    manage_parking.remove(item)
                    print(f'Đã xóa thành công xe có ID {input_id} ra khỏi bãi')
                    found = True
                    break
            if not found:
                print(f'Không tìm thấy xe có id {input_id}')
            print()
        case '5':
            print()
            print('Đã thoát chương trình!')
        case _:
            print('[Lỗi] Lựa chọn của bạn không hợp lệ, vui lòng nhập lại!')