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
from typing import Optional

app=FastAPI()

#test logic dengan fastapi tok, ga pakai database dulu
notes=[]

class Note(BaseModel):
    id: int
    text: str
    starred: bool = False

#create note
@app.post("/notes")
def create_note(note:Note):
    notes.append(note.dict())
    return notes

#get one note
@app.get("/notes/{note_id}")
def get_note(note_id:int):
    for note in notes:
        if note["id"]==note_id:
            return note
        
#update note
@app.put("/notes/{note_id}") #replacing the entire note
def update_note(note_id:int,updated_note:Note):
    for notedb in notes: #loopiing through each note from database
        if notedb["id"]==note_id:
            notedb.update(updated_note.dict())
            return notedb

#delete note
@app.delete("/notes/{note_id}") #replacing the entire note
def delete_note(note_id:int):
    for notedb in notes: #loopiing through each note from database
        if notedb["id"]==note_id:
            notes.remove(notedb)
            return f"Note dengan ID: {note_id} is deleted"

#show all notes
@app.get("/notes")
def list_notes():
    all_notes=[]
    for note in notes:
        all_notes.append(note)
    return all_notes

