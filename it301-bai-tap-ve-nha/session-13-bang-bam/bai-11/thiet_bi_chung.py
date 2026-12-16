"""Phát hiện nhiều tài khoản khách hàng Xanh SM dùng chung một thiết bị (dấu hiệu lạm dụng khuyến mãi)."""


def shared_devices(logins, limit):
    """Dict thiết bị -> list tài khoản khác nhau (thứ tự gặp lần đầu), chỉ gồm thiết bị có ít nhất limit tài khoản."""
    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 2:
        raise ValueError("Ngưỡng phải từ 2 trở lên")

    seen_pairs = set()          # Lưu (account, device) để kiểm tra đăng nhập lại trong O(1) trung bình
    accounts_by_device = {}     # Giữ thứ tự thiết bị và tài khoản xuất hiện lần đầu

    for account, device in logins:
        norm_account = account.strip().upper()
        norm_device = device.strip().upper()
        pair = (norm_account, norm_device)
        if pair in seen_pairs:
            continue
        seen_pairs.add(pair)
        accounts_by_device.setdefault(norm_device, []).append(norm_account)

    return {
        device: accounts
        for device, accounts in accounts_by_device.items()
        if len(accounts) >= limit
    }


def suspicious_accounts(logins, limit):
    """List tài khoản (không trùng, thứ tự gặp lần đầu trong kết quả shared_devices) cần khóa khuyến mãi."""
    devices = shared_devices(logins, limit)
    seen_accounts = set()       # Tránh trùng lặp O(1) trung bình khi 1 tài khoản ở nhiều thiết bị
    result = []
    for accounts in devices.values():
        for account in accounts:
            if account not in seen_accounts:
                seen_accounts.add(account)
                result.append(account)
    return result


def alert_lines(logins, limit):
    """Các dòng cảnh báo gửi nhóm chống gian lận."""
    devices = shared_devices(logins, limit)
    if not devices:
        return ["Không có thiết bị đáng ngờ"]
    return [
        f"Thiết bị {device}: {len(accounts)} tài khoản ({', '.join(accounts)})"
        for device, accounts in devices.items()
    ]


if __name__ == "__main__":
    logins = [("KH001", "dev-a1"), ("KH002", "DEV-B7"), ("KH003", "DEV-A1"), ("KH001", "DEV-A1"),
              ("KH004", "DEV-A1 "), ("KH005", "DEV-C3"), ("KH002", "DEV-C3"), ("kh006", "DEV-B7"), ("KH005", "DEV-B7")]
    for line in alert_lines(logins, 3):
        print(line)
    print("Khóa khuyến mãi (ngưỡng 2):", suspicious_accounts(logins, 2))
    try:
        shared_devices(logins, 1)
    except ValueError as error:
        print("Ngưỡng 1:", error)
