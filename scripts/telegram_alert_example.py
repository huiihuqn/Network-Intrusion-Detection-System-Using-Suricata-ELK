import time
import requests
import re

# =========================
# TELEGRAM CONFIG
# =========================

BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"

LOG_FILE = "/var/log/suricata/fast.log"

# chống spam alert
last_alert_time = {}
COOLDOWN = 30

# =========================
# SEND TELEGRAM
# =========================

def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    data = {
        "chat_id": CHAT_ID,
        "text": message
    }

    try:
        requests.post(url, data=data)
    except Exception as e:
        print(f"Lỗi gửi Telegram: {e}")

# =========================
# READ FAST.LOG REALTIME
# =========================

with open(LOG_FILE, "r") as file:

    # nhảy xuống cuối file
    file.seek(0, 2)

    while True:

        line = file.readline()

        if not line:
            time.sleep(1)
            continue

        print(line)

        current_time = time.time()

        # =========================
        # TỰ ĐỘNG LẤY TÊN ATTACK
        # =========================

        msg_match = re.search(r'\] (.*?) \[\*\*\]', line)

        if msg_match:
            attack_type = msg_match.group(1)
        else:
            continue

        # =========================
        # CHỐNG SPAM
        # =========================

        if attack_type in last_alert_time:

            if current_time - last_alert_time[attack_type] < COOLDOWN:
                continue

        last_alert_time[attack_type] = current_time

        # =========================
        # LẤY SOURCE IP / DEST IP
        # =========================

        ip_match = re.search(
            r'(\d+\.\d+\.\d+\.\d+):?\d*\s->\s(\d+\.\d+\.\d+\.\d+)',
            line
        )

        if ip_match:
            src_ip = ip_match.group(1)
            dst_ip = ip_match.group(2)
        else:
            src_ip = "Unknown"
            dst_ip = "Unknown"

        # =========================
        # MESSAGE
        # =========================

        message = (
            f"🚨 HỆ THỐNG IDS PHÁT HIỆN TẤN CÔNG 🚨\n\n"
            f"📌 Loại tấn công: {attack_type}\n"
            f"🎯 IP tấn công: {src_ip}\n"
            f"🛡️ IP mục tiêu: {dst_ip}\n"
            f"🕒 Thời gian: {time.strftime('%H:%M:%S - %d/%m/%Y')}"
        )

        print(message)

        # =========================
        # SEND ALERT
        # =========================

        send_telegram(message)
