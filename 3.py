student={
  101:"sawai",
  102:"prveen",
  103:"kunal"
}

today_attendance={
         101:"absent",
         102:"absent",
         103:"absent"
}
def mark_attendace(student_id):
   
    
    if(student_id in student):
        
            if(today_attendance.get(student_id) =="prsent"):
                return("attendance already markded")
            else:
                today_attendance[student_id]="prsent"
                return{
                "name":student[student_id],
                "id":student_id,
                "status":"prsent"
            }
            
    else:
        print("no student found")
 





print(mark_attendace(102))
print(mark_attendace(102))
print(mark_attendace(103))
print(mark_attendace(103))

