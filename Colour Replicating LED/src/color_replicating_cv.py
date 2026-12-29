import cv2 as cv
import numpy as np
import serial
import time
class live_video(): 
    def __init__(self):
        self.ser = serial.Serial(port='COM5',baudrate=115200,timeout=1)
        self.last_send = time.perf_counter()
        time.sleep(2)
    def capture_live_video(self):
        cap = cv.VideoCapture(1)
        box_size = 80
        half_size = box_size//2
        if not cap.isOpened():
            return
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                print("Error in capturing the live video")
                break
            height, width = frame.shape[:2]  # height = 640 , width = 480
            center_x , center_y = width//2 ,  height//2
            x1, y1 = center_x - half_size, center_y - half_size
            x2, y2 = center_x + half_size, center_y + half_size
            roi = frame[y1:y2, x1:x2].copy()
            cv.rectangle(frame,(x1,y1),(x2,y2),color=(255,0,0),thickness=2)
            cv.imshow('Webcam ',frame)

            if roi is not None and roi.size>0:
                cv.imshow("Live ROI", roi)
                roi_mean = np.mean(roi,axis=(0,1))
                b_mean = round(roi_mean[0])
                g_mean = round(roi_mean[1])
                r_mean = round(roi_mean[2])
                self.display_matching_color(r_mean,g_mean,b_mean)
                self.get_color_data(b_mean,g_mean,r_mean)
            if cv.waitKey(10) == ord('q'):
                break
        cap.release()
        cv.destroyAllWindows()
        self.ser.close()
        return

    def display_matching_color(self,r_mean,g_mean,b_mean):
        #  np.full() it the method which takes the shape, the fill value and the dtype. 
        # here shape is 200x200x3 for channels and the fill value for each channel is bgr means and dtype is uint8 as 
        # it is the default type for cv.imshow()
        frame = np.full((200, 200, 3), (b_mean, g_mean, r_mean), dtype=np.uint8)
        cv.imshow('Mean_Color',frame)
        
    def get_color_data(self,b, g, r):
        try:
            if time.perf_counter() - self.last_send >= 0.05:
                self.ser.write(f"{b},{g},{r}\n".encode('utf-8'))
                self.last_send = time.perf_counter()
            while self.ser.in_waiting > 0:
                print(self.ser.readline().decode("utf-8", errors="ignore").strip())

        except KeyboardInterrupt:
            self.ser.close()

cam = live_video()
cam.capture_live_video()