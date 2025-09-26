import sqlite3
from models.todo import Todo
from datetime import datetime
from utils.time_utils import TimeUtils

DB_NAME = "todos.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_task(content: str, due_date: datetime):
    
    due_date_str = TimeUtils.to_str(due_date)
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO todos (content, due_date, finish) VALUES (?,?,?)", 
        (content, due_date_str, 0)
        )
    conn.commit()
    todo_id = cur.lastrowid
    conn.close()
    return todo_id

def list_tasks():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, content, finish, created_in, due_date FROM todos")
    rows = cur.fetchall()
    conn.close()
    return [Todo(id=row[0], content=row[1], finish=row[2], created_in=row[3], due_date=row[4]) for row in rows]

def update_task(todo_id: int, content: str, due_date: datetime, finish: int):
    
    due_date_str = TimeUtils.to_str(due_date)
    
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE todos SET content = ?, finish = ?, due_date = ? WHERE id = ?",
        (content, finish, due_date_str, todo_id)
    )
    conn.commit()
    updated = cur.rowcount
    conn.close()
    return updated > 0

def delete_task(todo_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    conn.commit()
    deleted = cur.rowcount
    conn.close()
    return deleted > 0    

