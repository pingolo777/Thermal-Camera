import numpy as np
from scipy.io import loadmat
from pathlib import Path

class MatFile ():
    
    def __init__(self, path):
        self.path = Path(path)
        self.ext = self.path.suffix
        self.data = loadmat(path)
        # Extraer la matriz del video
        self.video_frames =self.data[list(self.data.keys())[3]]
        if self.ext == '.thrm':
            self.totalframes = self.video_frames.shape[0]
        elif self.ext == '.thrmi':
            self.totalframes = 0

    def get_videoFrame(self, index):
        if self.ext == '.thrm':
            return True , self.video_frames[index,:,:,:]
        elif self.ext == '.thrmi':
            if(self.video_frames.ndim == 4):
                return True , self.video_frames[0,:,:,:]
            elif(self.video_frames.ndim == 3):
                return True , self.video_frames[0,:,:]
    
"""if __name__ == "__main__":
    MatFile("video.mat")"""