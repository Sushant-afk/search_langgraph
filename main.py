from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model

from pydantic import BaseModel, Field
from typing_extensions import TypedDict
from dotenv import load_dotenv
from typing import Annotated, List

from woperations import serp_search, reddit_search_api


load_dotenv()


# llm = init_chat_model("gpt-4o")


class State(TypedDict):
    messages: Annotated[list, add_messages]
    user_question: str | None
    google_results: str | None
    bing_results: str | None
    reddit_results: str | None
    selected_reddit_urls: str | None
    reddit_post_data: list | None
    google_analysis: str | None
    bing_analysis: str | None
    reddit_analysis: str | None
    final_answer: str | None


def google_search(state: State):
    # query = state.get("user_question", "best sportswear brands")
    # google_results = serp_search(query, "google")
    # print(google_results)

    # return {"google_results": google_results}
    pass

def bing_search(state: State):
    # query = state.get("user_question", "best sportswear brands")
    # bing_results = serp_search(query, "bing")
    # print(bing_results)

    # return {"bing_results": bing_results}

    pass

def reddit_search(state: State):
    query = state.get("user_question", "best sportswear brands")
    reddit_results = reddit_search_api(query, "Past week", "Hot", 1)
    print(reddit_results)

    return {"reddit_results": reddit_results}

def analyze_reddit_posts(state: State):
    pass

def retrieve_reddit_posts(state: State):
    pass

def analyze_google_results(state: State):
    pass

def analyze_bing_results(state: State):
    pass

def analyze_reddit_results(state: State):
    pass

def synthesize_analyses(state: State):
    pass


graph_builder = StateGraph(State)

graph_builder.add_node("google_search", google_search)
graph_builder.add_node("reddit_search", reddit_search)
graph_builder.add_node("bing_search", bing_search)
graph_builder.add_node("analyze_reddit_posts", analyze_reddit_posts)
graph_builder.add_node("retrieve_reddit_posts", retrieve_reddit_posts)
graph_builder.add_node("analyze_reddit_results", analyze_reddit_results)
graph_builder.add_node("analyze_google_results", analyze_google_results)
graph_builder.add_node("analyze_bing_results", analyze_bing_results)
graph_builder.add_node("synthesize_analyses", synthesize_analyses)


graph_builder.add_edge(START, "google_search")
graph_builder.add_edge(START, "bing_search")
graph_builder.add_edge(START, "reddit_search")

graph_builder.add_edge("google_search", "analyze_reddit_posts")
graph_builder.add_edge("bing_search", "analyze_reddit_posts")
graph_builder.add_edge("reddit_search", "analyze_reddit_posts")
graph_builder.add_edge("analyze_reddit_posts", "retrieve_reddit_posts")

graph_builder.add_edge("retrieve_reddit_posts", "analyze_google_results")
graph_builder.add_edge("retrieve_reddit_posts", "analyze_bing_results")
graph_builder.add_edge("retrieve_reddit_posts", "analyze_reddit_results")

graph_builder.add_edge("analyze_google_results", "synthesize_analyses")
graph_builder.add_edge("analyze_bing_results", "synthesize_analyses")
graph_builder.add_edge("analyze_reddit_results", "synthesize_analyses")

graph_builder.add_edge("synthesize_analyses", END)


graph = graph_builder.compile()



def run_chatbot():
    print("welcome to falana dhimkana GPT...\n")
    while True:
        user_input = input("Ask anything. Type exit to exit the chat...\n")
        user_input = user_input.strip()
        if user_input.upper() == "EXIT":
            print("bye")
            break
        state = {
            "messages": [{"role": "user", "content": user_input}],
            "user_question": user_input,
            "google_results": None,
            "bing_results": None,
            "reddit_results": None,
            "selected_reddit_urls": None,
            "reddit_post_data": None,
            "google_analysis": None,
            "bing_analysis": None,
            "reddit_analysis": None,
            "final_answer": None
        }

        print("\nStarting parallel research process....\n")
        print("Launching google, bing and reddit searches...")

        final_state=  graph.invoke(state)
        final_answer = final_state.get("final_answer")

        if final_answer:
            print(f"\n Final answer: \n{final_answer}\n")

        print("-" * 80)

if __name__ == "__main__":
    run_chatbot()
