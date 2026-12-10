def image_histogram(image: list) -> list:
    """
    Returns a list of intensity and count pairs.
    """
    # Initialize 256 bins
    result=[0]* 256 # Output should be [0,0,0,0,0,....] probaly can use dictionary class

    #Iterate over the input pixels (column first)
    for column in image:
        #Iterate over the input pixels (row second)
        for row in column:
           result[row]+=1

    #prepare similar result to output
    array_output=[]
    for count,result1 in enumerate(result,start=0):
        if (result1!=0):
            array_output.append([count,result1])
                
    return array_output