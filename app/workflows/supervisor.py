from langgraph.graph import StateGraph, END
from . import level1_workflow, level2_workflow, level3_workflow

def router(state: dict) -> str:
    level = state.get('level')
    if level == 1:
        return 'level1'
    if level == 2:
        return 'level2'
    if level == 3:
        return 'level3'
    raise ValueError('Unknown level')

def build_supervisor():
    graph = StateGraph(dict)
    graph.add_node('router', router)
    graph.set_entry_point('router')

    graph.add_node('level1', level1_workflow.build_level1_graph())
    graph.add_node('level2', level2_workflow.build_level2_graph())
    graph.add_node('level3', level3_workflow.build_level3_graph())

    graph.add_edge('router', 'level1')
    graph.add_edge('router', 'level2')
    graph.add_edge('router', 'level3')

    graph.add_edge('level1', END)
    graph.add_edge('level2', END)
    graph.add_edge('level3', END)

    return graph.compile()
