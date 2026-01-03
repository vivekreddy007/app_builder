from pydantic import Field,BaseModel,ConfigDict
from typing import Optional
class File(BaseModel):
    path:str=Field(description="The path to the file to be created or modified")
    purpose:str=Field(description="The purpose of the file, e.g. 'main application logic','data processing module',etc.")
class Plan(BaseModel):
    name:str=Field(description="Th name of app to be build")
    description:str=Field(description="A oneline description of th app to be built,e.g.'A web application for calculating all maths problems '")
    techstack:str=Field(description="The tech stack to be used for the app, e.g. 'python','Javascript','react','flask',etc")
    features:list[str]=Field(description="A list f features that the app should have, e.g. 'user authentication','Data visualization',etc ")
    files:list[File] = Field(description="A list of files to be created, each with a 'path' and 'purpose'")


class ImplementationTask(BaseModel):
    filepath:str=Field(description="The path to the file to be modified")
    task_description:str=Field(description="A detailed description of the task to be performed on the file, e.g. 'add user authentication', 'implement data processing logic', etc. ")

class TaskPlan(BaseModel):
    implementation_steps:list[ImplementationTask]=Field(description="A list of steps to be taken to implement the task")
    model_config=ConfigDict(extra="allow")
class CoderState(BaseModel):
    task_plan:TaskPlan=Field(description="The plan for the task to be implemented")
    current_step_idx:int=Field(description="The index of the current step in the implementation steps")
    current_file_content: Optional[str]=Field(None,description="The content of the file currently being edited or created ")
