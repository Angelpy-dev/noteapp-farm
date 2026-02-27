#=====main features: =================
# 1. creates notes
# 2. view notes
# 3. edit notes
# 4. delete notes
# 5. display all notes in grid or list
#=====================================

#pip install import
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

#imports 
from pydantic import BaseModel
from database import db
from bson import ObjectId

notes_collection=db.notes 

app=FastAPI()

origins=[
    "https://fuzzy-goggles-7vjxxggxrprphrq4v-5173.app.github.dev" #this should be a string
]
app.add_middleware( 
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#ACTUAL API
class Note(BaseModel):
    title:str
    text: str
    starred: bool = False

#function to handle ObjectId , this function serialize _id and return dict
def note_serializer(note)->dict:
    return {
        "_id": str(note["_id"]),
        "title": note["title"],
        "text": note["text"],
        "starred":note["starred"]
    }

#create note
@app.post("/notes")
async def create_note(note:Note):
    try:
        note_dict=note.model_dump()
        inserted_note= await notes_collection.insert_one(note_dict)
        #! show user f"{note.title} berhasil ditambahkan"
        return{"inserted note with id":str(inserted_note.inserted_id)}
    except Exception as e:
        print("ERROR: ",e)
        raise HTTPException(status_code=500,detail=str(e))

#get note by id
@app.get("/notes/{note_id}")
async def get_one_note(note_id:str):
    #add error handling
    fetched_note=await notes_collection.find_one({"_id":ObjectId(note_id)})
    return note_serializer(fetched_note)

#update note, replacing the entire thing. 
#kayaknya bagus kalo iya di update entire thing BUT data yang mau diupdate ditampilkan di user dulu baru diedit.
@app.put("/notes/{note_id}")
async def update_note(note_id:str, revised_note:Note):
    #add error handling
    await notes_collection.update_one(
        {"_id":ObjectId(note_id)}, #this is the mapping
        {"$set":revised_note.model_dump()}) #this is the updating
    updated_result=await notes_collection.find_one({"_id":ObjectId(note_id)})
    return note_serializer(updated_result)
    
#delete note
@app.delete("/notes/{note_id}")
async def delete_note(note_id:str):
    #add error handling
    await notes_collection.delete_one({"_id":ObjectId(note_id)}) # this is the deleting process
    return{"message":"note successfully deleted!"}

#show all notes
@app.get("/notes")
async def get_all_notes():
    #ADD error handling
    all_notes=[] #to contain all notes
    async for note in notes_collection.find():
        all_notes.append(note_serializer(note))
    return all_notes





# #============Run this block to test==================================
# #test logic dengan fastapi tok, ga pakai database dulu
# notes=[]
# class Note(BaseModel):
#     id: int
#     text: str
#     starred: bool = False
# #create note
# @app.post("/notes")
# def create_note(note:Note):
#     notes.append(note.dict())
#     return notes
# #get one note
# @app.get("/notes/{note_id}")
# def get_note(note_id:int):
#     for note in notes:
#         if note["id"]==note_id:
#             return note   
# #update note
# @app.put("/notes/{note_id}") #replacing the entire note
# def update_note(note_id:int,updated_note:Note):
#     for notedb in notes: #loopiing through each note from database
#         if notedb["id"]==note_id:
#             notedb.update(updated_note.dict())
#             return notedb
# #delete note
# @app.delete("/notes/{note_id}") #replacing the entire note
# def delete_note(note_id:int):
#     for notedb in notes: #loopiing through each note from database
#         if notedb["id"]==note_id:
#             notes.remove(notedb)
#             return f"Note dengan ID: {note_id} is deleted"
# #show all notes
# @app.get("/notes")
# def list_notes():
#     all_notes=[]
#     for note in notes:
#         all_notes.append(note)
#     return all_notes
# #============End of the block=========================================