def is_face_known(face_distance,threshold=.5):
    if(face_distance<threshold):
        return("Known")
    else:
        return("Unknown")
    

print(is_face_known(0.4))
print(is_face_known(0.6))
