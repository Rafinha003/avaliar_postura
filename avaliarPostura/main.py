import cv2
from posture_detector import PostureDetector

def main():
    cap = cv2.VideoCapture(0)
    detector = PostureDetector()

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame, status, color = detector.process(frame)

        cv2.putText(
            frame,
            status,
            (20, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            color,
            3
        )

        cv2.imshow("Análise de Postura - Home Office", frame)

        if cv2.waitKey(1) & 0xFF == 27:  # ESC
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
