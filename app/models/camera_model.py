import cv2
import platform
import time

class CameraModel:

    def __init__(self,index,color_space = "Default") -> None:
        self.color_space = color_space
        self.index = index
        self.try_connect() 
    
    def get_frame(self):
        if  not self.cap or not self.cap.isOpened():
            time.sleep(1)
            self.try_connect()
        if self.cap != None and self.cap.isOpened():
            ret, frame = self.cap.read()
            if not ret:               
                self.release() 
                frame = None
                self.cap = None 
            return ret,frame
        return False, None  
        
    def fps (self):
        if self.cap != None:
            return self.cap.get(cv2.CAP_PROP_FPS)
        else:
            return -1
    
    #Release camera resources
    def release(self):
        self.cap.release()

    def try_connect(self):
        self.cap = cv2.VideoCapture(self.index)
        if self.cap.isOpened():
            # Configurar la cámara para que entregue frames en el formato deseado
            if(self.color_space != "Default"):
                # Obtener el sistema operativo
                os_name = platform.system()
                if(os_name == "Linux"):
                    # Configurar para evitar la conversión automática a BGR
                    self.cap.set(cv2.CAP_PROP_CONVERT_RGB, 0)
                self.cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*self.color_space))
        else:
            self.cap.release()
            self.cap = None
                    
