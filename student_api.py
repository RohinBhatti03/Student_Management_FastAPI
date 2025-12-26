from fastapi import FastAPI , HTTPException , Path , Query
from pydantic import BaseModel
import json
fapi = FastAPI()
class student(BaseModel):
    id: int
    name:str
    math:int
    science:int
    english:int
    attendance:int


def load_data():
    with open("student_ids.json","r") as f:
        return json.load(f)
@fapi.get("/")
def main():
    return {"message":"Welcome To My Student Management Record"}
@fapi.get("/students")
def all_students():
    data = load_data()
    return data
@fapi.get("/student/{id}")
def get_by_id(id : int):
    data = load_data()
    for student in data:
        if student["id"]==id:
            return student
    raise HTTPException(status_code=400)
@fapi.get("/student/{id}/total")
def total_marks(id:int):
    data = load_data()
    for student in data:
        if student["id"]==id:
            total = student["math"]+student["science"]+student["english"]
            return {"name":student["name"],
                    "total marks": total}
        
    raise HTTPException(status_code=400)
@fapi.get("/student/{id}/grade")
def grade(id:int):
    data = load_data()
    
    for student in data:
        if student["id"]==id:
          total = student["math"]+student["science"]+student["english"]
        
          if total>=250:
                return {"Name" : student["name"], "Grade" : 'A'}
                
          elif total>=200 and total<= 249:
                return {"Name" :student["name"], "Grade" : 'B'}
          elif total>=150 and total <=199:
                return {"Name" : student["name"], "Grade" : 'C'}
          elif total<= 149:
                return {"Name" : student["name"], "Grade" : 'Fail'}
    else:
        raise HTTPException(status_code=400)    
@fapi.get("/topper")
def topper():
    
  data = load_data()
  toper_student=data[0]
  toper_scores=toper_student["math"]+toper_student["english"]+toper_student["science"]
  for student in data :
      score=student["math"]+student["english"]+student["science"]
      if score>toper_scores:
       toper_scores=score
       toper_student=student
  return {"name":toper_student["name"]}
@fapi.get("/sort")
def sorted_data(by:str =Query(..., description="english , math , sciwnce & atteendance"),
                order:str = Query(description="asc or desc")):
    right_list =["english","science","math","attendance"]
    if by not in right_list:
        raise HTTPException(status_code=400)
    if order not in ["asc","desc"]:
        raise HTTPException(status_code=400)
    data = load_data()
    reverse = True if order =="desc" else False
    sorted_student = sorted(data,key = lambda x:x.get(by,0),reverse=reverse)
    return sorted_student
@fapi.get("/attendance_limit")
def limit(attendance_limit:int =Query(description="enter limit in range 0 to 100")):
    data = load_data()
    limited_student=[]
    for student in data:
        if student["attendance"] <= attendance_limit:
            limited_student.append(student)
    
    return limited_student
@fapi.post("/create")
def create_student(student:student):
    data = load_data()
    for s in data:
        if s["id"]==student.id:
            raise HTTPException(status_code=400, detail="student already there")
    data.append(student.dict())
    with open("student_ids.json","w") as f:
        json.dump(data,f,indent=4)
@fapi.put("/student_update/{id}")
def update(id:int , updated_student :student):
    data = load_data()
    for i , student in  enumerate(data):
        if student["id"]==id:
            data[i]=updated_student.dict()
            with open("student_ids.json","w") as f:
                json.dump(data,f,indent=4)
@fapi.delete("/delete/{id}")
def delete(id:int):
    data = load_data()
    for i , student in enumerate(data):
        if student["id"]==id:
            data.pop(i)
        with open("student_ids.json","w") as f:
            json.dump(data,f,indent=4)
    raise HTTPException(status_code=400, detail="student not found")        


