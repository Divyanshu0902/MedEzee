from pydantic import BaseModel


def users(BaseModel):
    username : str
    password : str
    user_id : str
    phone_no : str
    email : str
    address : str
    age : int
    date_of_birth : str
    current_location :str