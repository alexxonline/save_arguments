import inspect
import pickle

def save_args_to_pickle(filename="args_dump.pkl"):
    # 1. Get the frame of the caller (the function that called this one)
    frame = inspect.currentframe().f_back
    
    # 2. Get the arguments and their values from that frame
    args_info = inspect.getargvalues(frame)
    
    # 3. Build the dictionary {arg_name: arg_value}
    # This captures positional args, *args, and **kwargs
    captured_args = {arg: args_info.locals[arg] for arg in args_info.args}
    
    # Add *args and **kwargs if they exist
    if args_info.varargs:
        captured_args[args_info.varargs] = args_info.locals[args_info.varargs]
    if args_info.keywords:
        captured_args[args_info.keywords] = args_info.locals[args_info.keywords]

    # 4. Save to a pickle file
    with open(filename, 'wb') as f:
        pickle.dump(captured_args, f)
    
    print(f"Arguments successfully saved to {filename}")
    