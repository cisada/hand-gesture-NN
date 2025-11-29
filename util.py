#function for getting the angle between 2 landmarks

import numpy as np

def get_angle(a, b, c):
    radians = np.artcan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(a[1] - b[1], a[0] - b[0]) # d(bcx) - d(abx)
    angle = np.abs(np.degrees(radians))
    return angle


#function for getting the distance between 2 landmarks

def get_distance(landmark_list):
    if len(landmarks_list) < 2:
        return
    
    (x1, y1), (x2,y2) = landmarks_list[0], landmarks_list[1]
    #eucledian dist
    L = np.hypot(x2 - x1, y2 - y1)
    return np.interp(L, [0,1], [0, 1000])