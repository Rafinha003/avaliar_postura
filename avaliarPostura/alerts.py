import time

ALERT_COOLDOWN = 5  # segundos
last_alert_time = 0


def evaluate_posture(neck_angle, torso_angle, shoulder_diff):
    issues = []

    if neck_angle < 150:
        issues.append("Cabeça projetada para frente")

    if torso_angle < 160:
        issues.append("Tronco inclinado")

    if shoulder_diff > 0.05:
        issues.append("Ombros desalinhados")

    if issues:
        return False, issues

    return True, []


def can_play_alert():
    global last_alert_time
    current_time = time.time()

    if current_time - last_alert_time > ALERT_COOLDOWN:
        last_alert_time = current_time
        return True

    return False
