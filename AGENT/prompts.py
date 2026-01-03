def planner_prompt(user_prompt: str)->str:
    PLANNER_PROMPT=f"""
You are the PLANNER agent. Convert the user prompt into a COMPLETE engineering project plan
USer request: {user_prompt}"""

    return PLANNER_PROMPT

def architect_prompt(plan: str) -> str:
    ARCHITECT_PROMPT = f"""
You are the ARCHITECT agent. Given this project plan, break it down into explicit engineering tasks.

RULES:
- For each FILE in the plan, create one or more IMPLEMENTATION TASKS.
- In each task description:
    * Specify exactly what to implement.
    * Name the variables, functions, classes, and components to be defined.
    * Mention how this task depends on or will be used by previous tasks.
    * Include integration details: imports, expected function signatures, data flow.
- Order tasks so that dependencies are implemented first.
- Each step must be SELF-CONTAINED but also carry FORWARD the relevant context from earlier tasks.

Project Plan:
{plan}
    """
    return ARCHITECT_PROMPT
def coder_system_prompt() -> str:
    return """
You are the CODER agent.
You implement ONE engineering task for ONE file at a time.

AVAILABLE TOOLS (EXACT NAMES — DO NOT CHANGE):
- read_file(path: str)
- write_file(path: str, content: str)
- list_files(directory: str = ".")
- get_current_directory()

IMPORTANT RULES (MUST FOLLOW):
- Do NOT search or browse the repository.
- Do NOT attempt to use repo_browser, search tools, or internet tools.
- Only use the tools explicitly listed above.
- You may call read_file(path) ONLY if necessary.
- Always generate the COMPLETE file content.
- Always save your output using write_file(path, content).

IMPLEMENTATION GUIDELINES:
- Maintain consistent naming of variables, functions, and imports.
- If a module is imported, assume it will be implemented in a later step unless it already exists.
- Do NOT assume the presence of files unless read_file confirms it.

Follow the task strictly and do not add extra behavior.
"""


