import cv2 #for camera
import mediapipe as med # for hands
import pyautogui as Automouse # for mouse movement and double click and screenshot aparently
import Util
import random
import time
import webbrowser
from pynput.mouse import Button, Controller#for clicks and the physical mouse control 

screen_width,screen_height=Automouse.size()#screen measurements 
medHands = med.solutions.hands#create hands
import time  # Import the time module for tracking cooldowns

HEART_GESTURE_COOLDOWN = 30  #10 second cooldown to prevent rapids spawn like last time
previous_time = 0  # this is to keep the last time it was used

hands =medHands.Hands(# create Model for hands
    static_image_mode=False, #treat vidoe as video stream and track per frame
    model_complexity=1, #defines complexity
    min_detection_confidence=0.7, #minimumconfidence required to track hands
    min_tracking_confidence=0.7, #track hands across frames
    max_num_hands=2 #both left and right hands
)

def find_finger_tip(processed_output):
    if processed_output.multi_hand_landmarks:#To check is there's fingers
        hand_landmarks=processed_output.multi_hand_landmarks[0]#for the hand
        #print("finger found") #was used to check if finger was there
        return hand_landmarks.landmark[medHands.HandLandmark.INDEX_FINGER_TIP]#TO RETURN FINGER TIP
        
    return None #if there are no processed landmarks


#Move 
def move_mouse(index_finger_tip):#for my mouse to move if thumb is closed, then it will follow my index finger
    if index_finger_tip is not None:#if its not null
        x=int(index_finger_tip.x*screen_width)#get the x axis and times but actual screen width bruh
        y=int(index_finger_tip.y*screen_width)#get the y axis and times but actual screen height man
        Automouse.moveTo(x,y)

#Left Click
def is_left_click(landmark_list,thumb_index_dist):#for a left click if my thumb is open and i bend my index finger downwards
       
        return(Util.get_angle(landmark_list[5],landmark_list[6],landmark_list[8])<50 and #to check if the index finger is bent fully-ish
               Util.get_angle(landmark_list[9],landmark_list[10],landmark_list[12])>90 and#to check if the middle finger is straight(cause 180-ish is straight)
               thumb_index_dist>50)#to check if the thumb is straight

#Right Click
def is_Right_click(landmark_list,thumb_index_dist):#for a right click if my thumb is open and i bend my middle finger downwards
       
        return(Util.get_angle(landmark_list[9],landmark_list[10],landmark_list[12])<50 and #to check if the middle finger is bent fully-ish
               Util.get_angle(landmark_list[5],landmark_list[6],landmark_list[8])>90 and#to check if the index finger is straight(cause 180-ish is straight)
               thumb_index_dist>50)#to check if the thumb is straight

#double Click
def is_double_click(landmark_list,thumb_index_dist):#for a double click if my thumb is open and i bend both my middle and index fingers downwards
       
        return(Util.get_angle(landmark_list[5],landmark_list[6],landmark_list[8])<50 and #to check if the index finger is bent fully-ish
               Util.get_angle(landmark_list[9],landmark_list[10],landmark_list[12])<50 and #to check if the middle finger is bent fully-ish
               thumb_index_dist>50)#to check if the thumb is straight

#Screenshot
def is_Screen_Shot(landmark_list,thumb_index_dist):# I'm tired of commenting, ALL OF THEM ARE CLOSED MAN!!!
       
        return(Util.get_angle(landmark_list[5],landmark_list[6],landmark_list[8])<50 and
               Util.get_angle(landmark_list[9],landmark_list[10],landmark_list[12])<50 and 
               thumb_index_dist<50)

def send_heart_signal():
    global previous_time#to use everywhere
    current_time = time.time()  #to get the actual current time in seconds

    # to calculatr if the cooldown has passed
    if current_time - previous_time > HEART_GESTURE_COOLDOWN:
        webbrowser.open("secret.html")  # to vula the lovely HTML things
        previous_time = current_time  # to adjust old time to the new one
    #else:
        #print("Cooldown in effect. Please wait before trying it again fam")
     

def detect_gestures(frame,landmarks_list,processed_output):#detect movement signs
    
    if len(landmarks_list)>=21:#we need about 13 landmarks for the fingers
        index_finger_tip=find_finger_tip(processed_output)
        thumb_index_dist=Util.get_distance([landmarks_list[4],landmarks_list[5]])#calculate distance of fingers from screen
        orientaion=Util.get_angle(landmarks_list[5],landmarks_list[6],landmarks_list[8])#get angle of the fingers
        
        if thumb_index_dist<50 and orientaion>90:#if thumb is bent it moves by the tip of the index finger 
            move_mouse(index_finger_tip)

        #self explanitory now
        elif is_left_click(landmarks_list,thumb_index_dist):
             mouse = Controller()  # Create a mouse controller instance
             mouse.press(Button.left)
             mouse.release(Button.left)
             
             cv2.putText(frame,"Left click", (50,50), cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)#adding text on frame(object,text,(x,y),style,thickness, colour, etc)

        
        elif is_Right_click(landmarks_list,thumb_index_dist):
            mouse = Controller()  # Create a mouse controller instance
            mouse.press(Button.right)
            mouse.release(Button.right)
            cv2.putText(frame,"Right click", (50,50), cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)#adding text on frame(object,text,(x,y),style,thickness, colour, etc)
        
        elif is_double_click(landmarks_list,thumb_index_dist):
            Automouse.doubleClick() #WOW!!!
            
            cv2.putText(frame,"Double click", (50,50), cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)#adding text on frame(object,text,(x,y),style,thickness, colour, etc)
        
        elif is_Screen_Shot(landmarks_list,thumb_index_dist):
             image=Automouse.screenshot()
             num=random.randint(1,10000)
             image.save(f'my_screen_shot_{num}.png')

             cv2.putText(frame,"ScreenShot", (50,50), cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)#adding text on frame(object,text,(x,y),style,thickness, colour, etc)
        '''  if processed_output.multi_hand_landmarks and len(processed_output.multi_hand_landmarks) == 2:
            hand1 = processed_output.multi_hand_landmarks[0].landmark
            hand2 = processed_output.multi_hand_landmarks[1].landmark
            
            if Util.is_heart_shape(hand1, hand2):
                send_heart_signal()  # Send signal to HTML
                cv2.putText(frame,"ScreenShot", (50,50), cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)#adding text on frame(object,text,(x,y),style,thickness, colour, etc)
        '''


def mainMethod():
    capturing=cv2.VideoCapture(0)#main camera used
    draw = med.solutions.drawing_utils#for drawing
    try:
        while capturing.isOpened():
            ret,frame=capturing.read() #returns boolean and frame (true or false)

            if not ret:#if no camera, break
                break
            
            frame=cv2.flip(frame, 1)#to make camera look like a mirror,(flip horizontal)
            frameRGB =cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)#REQUIRED TO PROCESS PIPELINE

            processed_output=hands.process(frameRGB)#to keep all processed stuff
            
            landmarks_list=[]#see all landmarks

            if processed_output.multi_hand_landmarks:#if its detected
                hand_landmarks = processed_output.multi_hand_landmarks[0]#take landmark from one hand
                draw.draw_landmarks(frame,hand_landmarks,medHands.HAND_CONNECTIONS)#draw and see the land marks

                for landmark in hand_landmarks.landmark:#too loop through all the marks

                    landmarks_list.append((landmark.x,landmark.y))#push into array list as a co-ordinate
                    
                    #print(landmarks_list)
            
            detect_gestures(frame,landmarks_list,processed_output)
            cv2.imshow("Frame", frame)#to show frame that is captured

            if cv2.waitKey(1) & 0xFF == ord("q"): #if after 1 milisecond if we enter q the while loop will end
                break 
    
    finally:#properly close the video camera
        capturing.release()
        cv2.destroyAllWindows()
    
if __name__ =="__main__":#if we import this to another python file, the method won't run
    mainMethod()