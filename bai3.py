import logging

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]

def find_match(match_list, match_id):
    for match in match_list:
        if match.get("match_id") == match_id:
            return match
    return None


def determine_winner(match):
    try:
        if match.get("status") == "Pending":
            return "Not Started"

        a = match.get("score_a", 0)
        b = match.get("score_b", 0)

        if a == b:
            return "Draw"
        return match["team_a"] if a > b else match["team_b"]

    except KeyError as e:
        logging.error(f"Missing key in match data: {e}")
        return "Data Error"


def is_valid_int(value):
    return isinstance(value, int) and value >= 0


def display_matches(match_list):
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10} | {'Đội A':<13} | {'Đội B':<13} | {'Tỷ số':<14} | ")
    print("-" * 70)

    for m in match_list:
        print(
            f"{m.get('match_id'):10} | "
            f"{m.get('team_a'):13} | "
            f"{m.get('team_b'):13} | "
            f"{m.get('score_a')}-{m.get('score_b'):<4} | "
            f"{m.get('status')}"
        )

    logging.info("User viewed the match list.")


def add_match(match_list):
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()
    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return

    if find_match(match_list, match_id):
        print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
        logging.warning(f"Match ID {match_id} already exists.")
        return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }

    match_list.append(new_match)
    print(f"Thành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")


def input_score(team_name):
    while True:
        try:
            value = input(f"Nhập điểm {team_name}: ")
            score = int(value)

            if score < 0:
                logging.error(f"Negative score input detected: {score}")
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                continue

            return score

        except ValueError as e:
            logging.error(f"Invalid score input. Error: {e}")
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")


def update_score(match_list):
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")

    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    match = find_match(match_list, match_id)

    if not match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return

    print(f"\nTrận đấu: {match['team_a']} vs {match['team_b']} ({match['status']})")

    score_a = input_score("Đội A")
    score_b = input_score("Đội B")

    match["score_a"] = score_a
    match["score_b"] = score_b

    if score_a != 0 or score_b != 0:
        match["status"] = "Completed"
    else:
        confirm = input("Tỷ số đang là 0-0. Trận đã hoàn thành? (y/n): ").lower()
        match["status"] = "Completed" if confirm == "y" else "Pending"

    print(f"Thành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")


def generate_report(match_list):
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed = 0

    for m in match_list:
        if m.get("status") != "Completed":
            continue

        winner = determine_winner(m)
        print(f"{m['match_id']}: {m['team_a']} {m['score_a']}-{m['score_b']} {m['team_b']} | Kết quả: {winner}")
        completed += 1

    if completed == 0:
        print("Chưa có trận đấu nào hoàn thành.")

    print(f"\nTổng số trận đã hoàn thành: {completed}")
    logging.info("User generated tournament report.")


def show_menu():
    print("""
===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====
1. Hiển thị lịch thi đấu & Kết quả
2. Thêm trận đấu mới
3. Cập nhật tỷ số trận đấu
4. Báo cáo thống kê
5. Thoát chương trình
==================================================
""")


def main():
    while True:
        show_menu()

        try:
            choice = int(input("Chọn chức năng (1-5): "))
        except ValueError:
            print("Vui lòng nhập số từ 1-5.")
            logging.warning("Invalid menu choice selected")
            continue

        if choice == 1:
            display_matches(matches)
        elif choice == 2:
            add_match(matches)
        elif choice == 3:
            update_score(matches)
        elif choice == 4:
            generate_report(matches)
        elif choice == 5:
            logging.info("System shutdown")
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")
            logging.warning("Invalid menu choice selected")


if __name__ == "__main__":
    main()