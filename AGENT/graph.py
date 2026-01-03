from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langgraph.prebuilt import create_react_agent
from AGENT.prompts import *
from AGENT.states import *
from AGENT.tools import *
from langchain_core.globals import set_verbose,set_debug
init_project_root()



from langgraph.constants import END
from langgraph.graph import StateGraph
load_dotenv()
llm = ChatGroq(model="openai/gpt-oss-120b")


from pydantic import BaseModel,Field


set_verbose(False)
set_debug(False)


def planner_agent(state:dict)->dict:
    user_prompt=state["user_prompt"]
    resp = llm.with_structured_output(Plan).invoke(planner_prompt(user_prompt))
    return {"plan":resp}
def architech_agent(state:dict)->dict:
    plan: Plan=state["plan"]
    resp=llm.with_structured_output(TaskPlan).invoke(architect_prompt(plan))
    if resp is None:
        raise Exception("Architech did not return a valid response!!! ")
    resp.plan=plan
    return {"task_plan":resp}
def coder_agent(state:dict)->dict:
    coder_state=state.get("coder_state")
    if coder_state is None:
        coder_state=CoderState(task_plan=state["task_plan"],current_step_idx=0)


    steps=coder_state.task_plan.implementation_steps
    if coder_state.current_step_idx>=len(steps):
        return {"coder_state":coder_state,"status":"DONE"}
    current_task=steps[coder_state.current_step_idx]
    existing_content = read_file.invoke(
        {"path": current_task.filepath}
    )
    existing_content=existing_content[:500]

    user_prompt=(
        f"Task: {current_task.task_description}\n"
        f"File:{current_task.filepath}\n"
        f"Existing content:\n{existing_content}\n"
        "Use write_file(path,content) to save your changes."
    )
    system_prompt=coder_system_prompt()

    coder_tools=[read_file,write_file,list_files,get_current_directory]
    react_agent=create_react_agent(llm,coder_tools)
    react_agent.invoke({"messages":[{"role":"system","content":system_prompt},
                                {"role":"user","content":user_prompt}]})
    coder_state.current_step_idx+=1
    return {"coder_state":coder_state}
graph=StateGraph(dict)
graph.add_node("planner",planner_agent)
graph.add_node("architech",architech_agent)
graph.add_node("coder",coder_agent)

graph.add_edge("planner","architech")
graph.add_edge("architech","coder")
graph.add_conditional_edges("coder",lambda s : "END" if s.get("status")=="DONE" else "coder",{"END":END,"coder":"coder"})
graph.set_entry_point("planner")

agent=graph.compile()

if __name__=="__main__":
    user_prompt = "create a notes app for me , which should store all notes i write."
    result = agent.invoke({"user_prompt": user_prompt}, {"recursion_limit": 100})
    print(result)








