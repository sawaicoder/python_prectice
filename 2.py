from datetime import datetime

student={
  101:"sawai",
  102:"prveen",
  103:"kunal"
}

def mark_attendence(student_id):
    if student_id in student:
       time=datetime.now()
       return {
           "time": time.strftime("%H:%M:%S"),
           "date":time.strftime("%D,%M,%Y"),
           "id": student_id,
           "name":student[student_id],
           "status":"present",
        }
    
       

                
      
    else:
        return("studnet not found")




