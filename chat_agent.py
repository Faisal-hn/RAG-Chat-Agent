# Task 6: Import the Libraries for Chat Agent
import chainlit as cl
from chainlit.input_widget import Select, TextInput
from llama_index.llms.openai import OpenAI
from llama_index.core.tools.query_engine import QueryEngineTool
from llama_index.core.tools.types import ToolMetadata
from llama_index.core import PromptTemplate
# from llama_index.core.agent.react.base import ReActAgent  
from llama_index.core.agent import ReActAgent                 
from llama_index.core.chat_engine.types import AgentChatResponse # Probably not required
from index_wikipages import create_index
from utils import get_apikey



# Globals used to store runtime objects across Chainlit event hooks
index = None
agent = None

# Task 7: Initialize the Settings Menu
# Initializes the chat settings when the app starts
@cl.on_chat_start
async def on_chat_start():
    await cl.ChatSettings(
        [
            # Dropdown for selecting a DeepSeek model via OpenRouter
            Select(
                id="MODEL",
                label="DeepSeek - Model",
                values=[
                    "deepseek/deepseek-r1:free",
                    "deepseek/deepseek-chat-v3-0324:free",
                ],
                initial_index=1,
            ),
            # Text input for entering a Wikipedia topic
            TextInput(id="WikiPageRequest", label="Request Wikipage"),
        ]
    ).send()

    # Prompt user to configure model and topic before starting
    await cl.Message(
        content="⚙️ Please configure the model and topic in settings before chatting."
    ).send()



# Task 8: Create the Wikipedia Search Engine
# Creates a query engine from the given index and LLM for compact Wikipedia search
def wikisearch_engine(index, llm):
    query_engine = index.as_query_engine(
        response_mode="compact",     # Returns concise results
        verbose=True,                # Enables detailed output for debugging
        similarity_top_k=3,          # Limit to top 3 most similar chunks
        llm=llm                      # Language model to use for generating responses
    )
    return query_engine



# Task 9: Create the ReAct Agent
# Creates and returns a ReAct agent using the selected LLM model and Wikipedia index
# def create_react_agent(MODEL, index):
#     global llm

#     # Initialize the LLM via OpenRouter using the model selected by the user
#     llm = OpenAI(
#         api_key=get_apikey(),
#         api_base="https://openrouter.ai/api/v1",
#         model_name=MODEL,
#     )

#     # Set up a query engine tool for Wikipedia search
#     query_engine_tool = QueryEngineTool(
#         query_engine=wikisearch_engine(index, llm),
#         metadata=ToolMetadata(
#             name="Wikipedia",
#             description="Useful for searching Wikipedia for information. Input should be a specific question or topic to search for.",
#         ),
#     )

#     tools = [query_engine_tool]
#     tool_names_str = ", ".join([tool.metadata.name for tool in tools])

#     # Define the ReAct agent prompt
#     react_template = f"""You are a helpful AI assistant. Use the available tools to answer the user's question.
#     Available Tools:
#     - Wikipedia: Useful for searching Wikipedia for information. Input: a specific question or topic to search for.

#     Use this format:

#     Question: the input question you must answer
#     Thought: reason step-by-step to determine the best course of action. Formulate a specific search query if needed.
#     Action: the name of the tool to use (only "{tool_names_str}")
#     Action Input: the specific question or topic to search for on Wikipedia (e.g., 'best restaurants in Paris')

#     Observation: the result of the action

#     ... (repeat Thought/Action/Action Input/Observation as needed)

#     Thought: I have the final answer
#     Final Answer: the final answer to the user's question

#     Begin!

#     Question: {{input}}
#     Thought:{{agent_scratchpad}}"""

#     react_prompt = PromptTemplate(template=react_template)

#     # Build the agent with the prompt, tool, and LLM
#     agent = ReActAgent.from_tools(
#         tools=tools,
#         llm=llm,
#         prompt=react_prompt,
#         verbose=True,
#         handle_parsing_errors=True,
#         max_iterations=5,
#     )

#     return agent






# Task 9: Create the ReAct Agent
# Creates and returns a ReAct agent using the selected LLM model and Wikipedia index
# def create_react_agent(MODEL, index):
#     global llm

#     # Initialize the LLM via OpenRouter using the model selected by the user
#     llm = OpenAI(
#         api_key=get_apikey(),
#         api_base="https://openrouter.ai/api/v1",
#         model_name=MODEL,
#     )

#     # Set up a query engine tool for Wikipedia search
#     query_engine_tool = QueryEngineTool(
#         query_engine=wikisearch_engine(index, llm),
#         metadata=ToolMetadata(
#             name="Wikipedia",
#             description="Useful for searching Wikipedia for information. Input should be a specific question or topic to search for.",
#         ),
#     )

#     tools = [query_engine_tool]
#     tool_names_str = ", ".join([tool.metadata.name for tool in tools])

#     # Define the ReAct agent prompt
#     react_template = f"""You are a helpful AI assistant. Use the available tools to answer the user's question.
#     Available Tools:
#     - Wikipedia: Useful for searching Wikipedia for information. Input: a specific question or topic to search for.

#     Use this format:

#     Question: the input question you must answer
#     Thought: reason step-by-step to determine the best course of action. Formulate a specific search query if needed.
#     Action: the name of the tool to use (only "{tool_names_str}")
#     Action Input: the specific question or topic to search for on Wikipedia (e.g., 'best restaurants in Paris')

#     Observation: the result of the action

#     ... (repeat Thought/Action/Action Input/Observation as needed)

#     Thought: I have the final answer
#     Final Answer: the final answer to the user's question

#     Begin!

#     Question: {{input}}
#     Thought:{{agent_scratchpad}}"""

#     react_prompt = PromptTemplate(template=react_template)

#     # Build the agent with the prompt, tool, and LLM using the constructor
#     agent = ReActAgent(
#         tools=tools,
#         llm=llm,
#         system_prompt=react_template,
#         verbose=True,
#         max_iterations=5,
#     )

#     return agent



# # Task 10: Finalize the Settings Menu
# # Triggered whenever the user updates the settings menu (e.g., model or topic)
# @cl.on_settings_update
# async def setup_agent(settings):
#     global agent  # Access the global agent so it can be updated
#     global index  # Access the global index to store the Wikipedia search index

#     # Extract the requested Wikipedia topic(s) from settings
#     query = settings["WikiPageRequest"]
#     if not isinstance(query, str):
#         query = str(query)

#     # Create a document index for the given Wikipedia topic(s)
#     index = create_index(query)
#     print("Index created for query:", query)

#     # Log the full settings for debugging purposes
#     print("on_settings_update", settings)

#     # Get the selected model name from settings
#     MODEL = settings["MODEL"]
#     if not isinstance(MODEL, str):
#         MODEL = str(MODEL)

#     # Create a new ReAct agent using the model and indexed documents
#     agent = create_react_agent(MODEL, index)

#     # Send confirmation message to the chat UI
#     await cl.Message(
#         author="Agent", content=f"""Wikipage(s) "{query}" successfully indexed"""
#     ).send()



# # # Task 11: Script the Chat Interactions
# # @cl.on_message
# # async def main(message: str):
# #     global agent  # Access the global agent instance

# #     # Log the content of the incoming user message
# #     print("Received message:", message.content)

# #     if agent:
# #         # If the agent is initialized, use it to generate a response
# #         response = await cl.make_async(agent.chat)(message.content)
# #         print("response:", response, "\n\n")  # Log the raw agent response for debugging

# #         # Send the agent's response back to the user
# #         await cl.Message(author="Agent", content=response.response).send()
# #     else:
# #         # Notify user if the agent hasn’t been set up via settings
# #         await cl.Message(
# #             author="Agent",
# #             content="Agent not initialized. Please set a WikiPageRequest in the settings."
# #         ).send()




# # Task 11: Script the Chat Interactions
# @cl.on_message
# async def main(message: str):
#     global agent  # Access the global agent instance

#     # Log the content of the incoming user message
#     print("Received message:", message.content)

#     if agent:
#         # If the agent is initialized, use it to generate a response
#         response = await cl.make_async(agent.run)(message.content)
#         print("response:", response, "\n\n")  # Log the raw agent response for debugging

#         # Send the agent's response back to the user
#         await cl.Message(author="Agent", content=str(response)).send()
#     else:
#         # Notify user if the agent hasn't been set up via settings
#         await cl.Message(
#             author="Agent",
#             content="Agent not initialized. Please set a WikiPageRequest in the settings."
#         ).send()








# Task 9: Create the Wikipedia Query Engine (simplified approach)
def create_wiki_query_engine(MODEL, index):
    global llm

    # Initialize the LLM via OpenRouter using the model selected by the user
    llm = OpenAI(
        api_key=get_apikey(),
        api_base="https://openrouter.ai/api/v1",
        model_name=MODEL,
    )

    # Create a query engine directly from the index
    query_engine = index.as_query_engine(
        response_mode="compact",
        verbose=True,
        similarity_top_k=3,
        llm=llm
    )
    
    return query_engine

# Task 10: Finalize the Settings Menu (updated)
@cl.on_settings_update
async def setup_agent(settings):
    global agent  # We'll use this to store the query engine
    global index

    # Extract the requested Wikipedia topic(s) from settings
    query = settings["WikiPageRequest"]
    if not isinstance(query, str):
        query = str(query)

    # Create a document index for the given Wikipedia topic(s)
    index = create_index(query)
    print("Index created for query:", query)

    # Log the full settings for debugging purposes
    print("on_settings_update", settings)

    # Get the selected model name from settings
    MODEL = settings["MODEL"]
    if not isinstance(MODEL, str):
        MODEL = str(MODEL)

    # Create a query engine instead of an agent
    agent = create_wiki_query_engine(MODEL, index)

    # Send confirmation message to the chat UI
    await cl.Message(
        author="Agent", content=f"""Wikipage(s) "{query}" successfully indexed"""
    ).send()

# Task 11: Script the Chat Interactions (updated)
@cl.on_message
async def main(message: str):
    global agent  # This now stores the query engine

    # Log the content of the incoming user message
    print("Received message:", message.content)

    if agent:
        # If the query engine is initialized, use it to generate a response
        response = await cl.make_async(agent.query)(message.content)
        print("response:", response, "\n\n")  # Log the raw response for debugging

        # Send the response back to the user
        await cl.Message(author="Agent", content=str(response)).send()
    else:
        # Notify user if the query engine hasn't been set up via settings
        await cl.Message(
            author="Agent",
            content="Query engine not initialized. Please set a WikiPageRequest in the settings."
        ).send()


