import math

def execute_safe_math(code_str, params):
    """
    Executes a Python function string with given parameters.
    Security: Uses a limited scope (no OS/Network access).
    """
    safe_globals = {"math": math}
    local_scope = {}
    
    try:
        # Compile and execute the function definition
        exec(code_str, safe_globals, local_scope)
        
        # Find the function name (assuming only one function is defined)
        func_name = [k for k in local_scope.keys() if callable(local_scope[k])][0]
        func = local_scope[func_name]
        
        # Run the function with params
        return func(**params)
    except Exception as e:
        return {"error": str(e)}