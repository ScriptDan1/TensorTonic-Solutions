import math

def rotate_image(image: list, angle_degrees: float) -> list:
    """
    Returns the counterclockwise nearest-neighbor rotation.
    """
    # Calculating center column coordinate
    h,w=len(image),len(image[0])
    c_y, c_x=(h-1)/2,(w-1)/2

    #Convert angle to radians
    angle_rad=(angle_degrees*math.pi/180)

    #Create output array same with output layer
    result=[]

    for y in range(h):
        column_result=[]
        for x in range(w):
            dy=y-(c_y)
            dx=x-(c_x)
            #inverse rotation source coodinates
            s_y=round(c_y+ dy*math.cos (angle_rad)+ dx*math.sin(angle_rad))
            s_x=round(c_x-dy* math.sin (angle_rad)+ dx*math.cos(angle_rad))
            
            #concatenate
            if h>=s_y>=0 or w>=s_x>=0:
                column_result.append(image[s_y][s_x])
            else:
                column_result.fill()
        result.append(column_result)
                
    return result