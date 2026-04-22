import json
import os
import sys

def check_condition(cond, state):
    if cond["type"] == "default":
        return True
    if cond["type"] == "answer_in":
        node_id = cond["node"]
        values = cond["values"]
        return state["answers"].get(node_id) in values
    if cond["type"] == "signal_gte":
        k1 = cond["signal1"]
        k2 = cond["signal2"]
        return state["signals"].get(k1, 0) >= state["signals"].get(k2, 0)
    return False

def run_agent():
    # Load JSON
    script_dir = os.path.dirname(os.path.abspath(__file__))
    tree_path = os.path.join(script_dir, "..", "tree", "reflection-tree.json")
    
    if not os.path.exists(tree_path):
        print(f"Error: Could not find tree file at {tree_path}")
        sys.exit(1)
        
    with open(tree_path, "r", encoding="utf-8") as f:
        tree = json.load(f)
    
    nodes_by_id = { n["id"]: n for n in tree["nodes"] }
    
    state = {
        "answers": {},
        "signals": {
            "axis1:internal": 0,
            "axis1:external": 0,
            "axis2:contribution": 0,
            "axis2:entitlement": 0,
            "axis3:altrocentric": 0,
            "axis3:selfcentric": 0
        }
    }
    
    current_id = "START"
    
    print("\n" + "="*50)
    print("      DAILY REFLECTION AGENT      ")
    print("="*50 + "\n")

    while current_id:
        node = nodes_by_id.get(current_id)
        if not node:
            print(f"[Error: Dead end at {current_id}]")
            break
            
        # Interpolation 
        interp_vars = {
            "axis1.dominant": "internal" if state["signals"]["axis1:internal"] >= state["signals"]["axis1:external"] else "external",
            "axis2.dominant": "contribution" if state["signals"]["axis2:contribution"] >= state["signals"]["axis2:entitlement"] else "entitlement",
            "axis3.dominant": "altrocentric" if state["signals"]["axis3:altrocentric"] >= state["signals"]["axis3:selfcentric"] else "self-centric",
        }
        interp_vars.update(state["answers"])
        
        text = node.get("text", "")
        if text:
            for k, v in interp_vars.items():
                text = text.replace(f"{{{k}}}", str(v))
        
        if node["type"] in ["start", "reflection", "bridge", "summary"]:
            print(f"\n> {text}")
            if node["type"] in ["reflection", "bridge", "summary"]:
                input("\n[Press Enter to continue...]")
            next_id = node.get("target")
            current_id = next_id
            
        elif node["type"] == "question":
            print(f"\n> {text}")
            opts = node.get("options", [])
            for idx, o in enumerate(opts):
                print(f"  {idx + 1}. {o['text']}")
            
            choice = -1
            while True:
                try:
                    val = input("\nSelect an option (1-" + str(len(opts)) + "): ")
                    choice = int(val)
                    if 1 <= choice <= len(opts):
                        break
                except ValueError:
                    pass
            
            sel_opt = opts[choice - 1]
            state["answers"][current_id] = sel_opt["text"].lower() if sel_opt["text"] else ""
            
            # The exact text for A1_OPEN
            state["answers"][current_id] = sel_opt["text"]
            
            sig = sel_opt.get("signal")
            if sig:
                state["signals"][sig] = state["signals"].get(sig, 0) + 1
            
            current_id = sel_opt.get("target")

        elif node["type"] == "decision":
            routes = node.get("routing", [])
            next_id = None
            for r in routes:
                if check_condition(r["condition"], state):
                    next_id = r["target"]
                    break
            current_id = next_id
            
        elif node["type"] == "end":
            print(f"\n> {text}")
            print("\nSession complete. Have a good evening.\n")
            break

if __name__ == "__main__":
    try:
        run_agent()
    except KeyboardInterrupt:
        print("\nSession ended early. Goodbye!")
