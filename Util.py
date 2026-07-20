import numpy as nump #for the angle
def get_angle(a,b,c):#get the angle for the fingers
    radians = nump.arctan2(c[1]-b[1],c[0]-b[0])-nump.arctan2(a[1]-b[1],a[0]-b[0])
    #eish maths man, you get the difference between the angle created by ab and the x axis and bc and the x axis as-well 
    #this si for the angle ab and bc
    angle=nump.abs(nump.degrees(radians))#to convert to an actual angle

    return angle

def get_distance(landmark_list):#to get the distance
    if len(landmark_list)<2:#you need 2 points to calculate distance
        return
    
    (x1,y1),(x2,y2)=landmark_list[0],landmark_list[1]#how your stored the points
    L=nump.hypot(x2-x1,y2-y1)#calculate using distance formula

    return nump.interp(L,[0,1],[0,1000])#multiplying it to 1000 to make the value for comfortable to use

import numpy as np  # Missing import

import numpy as np  # Importing numpy

def is_heart_shape(landmarks1, landmarks2):
    if landmarks1 and landmarks2:
        # Get index fingertips (8) and thumbs (4)
        index_finger1 = landmarks1[8]
        index_finger2 = landmarks2[8]
        thumb1 = landmarks1[4]
        thumb2 = landmarks2[4]

        # Compute distances between corresponding landmarks of both hands
        index_dist = np.linalg.norm(np.array([index_finger1.x, index_finger1.y]) - np.array([index_finger2.x, index_finger2.y]))
        thumb_dist = np.linalg.norm(np.array([thumb1.x, thumb1.y]) - np.array([thumb2.x, thumb2.y]))

        # Adjust thresholds for heart detection; increase the values to detect heart shape better
        if index_dist < 0.1 and thumb_dist < 0.15:
            return True  # Detected heart gesture
    return False
