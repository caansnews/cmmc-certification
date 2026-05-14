from langgraph.graph import StateGraph, END

def scope_systems(state: dict) -> dict:
    state['scope'] = 'Level 1 scope identified'
    return state

def gap_assessment(state: dict) -> dict:
    state['gaps'] = ['Example L1 gap']
    return state

def build_level1_graph():
    graph = StateGraph(dict)
    graph.add_node('scope_systems', scope_systems)
    graph.add_node('gap_assessment', gap_assessment)
    graph.set_entry_point('scope_systems')
    graph.add_edge('scope_systems', 'gap_assessment')
    graph.add_edge('gap_assessment', END)
    return graph.compile()
