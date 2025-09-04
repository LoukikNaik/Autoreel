from langgraph.graph import StateGraph, END
from ..state import ReelState
from ..agents import supervisor, script, audio, images, video

def build_graph():
    graph = StateGraph(ReelState)
    graph.add_node("supervisor", supervisor.supervisor_agent)
    graph.add_node("script", script.script_agent)
    graph.add_node("audio", audio.audio_agent)
    graph.add_node("images", images.image_agent)
    graph.add_node("video", video.video_assembler_agent)

    graph.set_entry_point("supervisor")
    graph.add_edge("supervisor", "script")
    graph.add_edge("script", "audio")
    graph.add_edge("script", "images")
    graph.add_edge("audio", "video")
    graph.add_edge("images", "video")
    graph.add_edge("video", END)

    return graph.compile()
