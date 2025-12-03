import os
import sys
import random
from datetime import datetime
import pytz

# --- COLORS FOR TERMINAL ---
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

print(f"{YELLOW}Initializing Multi-Tool Agent...{RESET}")

# --- IMPORTS ---
try:
    from langchain_ollama import ChatOllama, OllamaEmbeddings
    from langchain_community.vectorstores import Chroma
    from langchain_community.document_loaders import DirectoryLoader, TextLoader
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    from langchain_core.prompts import ChatPromptTemplate
except ImportError as e:
    print(f"{RED}Critical Import Error: {e}{RESET}")
    print("Run: pip install -r requirements.txt")
    sys.exit(1)

# ==========================================
# 🛠️ PART 1: THE TOOLS (Hands)
# ==========================================

# 1. TIME TOOL (Real Logic)
def get_current_time_func(query=""):
    try:
        query = query.lower()
        if "india" in query or "delhi" in query or "mumbai" in query:
            tz_str = "Asia/Kolkata"
        elif "new york" in query or "usa" in query:
            tz_str = "America/New_York"
        elif "london" in query or "uk" in query:
            tz_str = "Europe/London"
        elif "tokyo" in query or "japan" in query:
            tz_str = "Asia/Tokyo"
        else:
            tz_str = "Asia/Kolkata" # Default
            
        tz = pytz.timezone(tz_str)
        now = datetime.now(tz)
        return now.strftime(f"%A, %Y-%m-%d %H:%M:%S %Z (Zone: {tz_str})")
    except:
        return f"UTC Time: {datetime.now(pytz.utc)}"

# 2. WEATHER TOOL (Simulated for Stability/Speed)
def get_weather_func(query=""):
    # Extract city (simple logic)
    words = query.split()
    city = words[-1] if words else "Unknown City"
    if "in" in words:
        try:
            city_idx = words.index("in") + 1
            city = words[city_idx].capitalize()
        except: pass
        
    conditions = ["Sunny", "Cloudy", "Rainy", "Partly Cloudy"]
    temp = random.randint(20, 35)
    return f"Weather in {city}: {random.choice(conditions)}, {temp}°C (Simulated)"

# 3. EXCHANGE RATE TOOL (Simulated)
def get_exchange_rate_func(query=""):
    # Mocking standard rates
    return "Current Rates (Simulated): 1 USD = 84.50 INR | 1 EUR = 91.20 INR | 1 GBP = 105.10 INR"

# ==========================================
# 📚 PART 2: RAG SETUP (Knowledge)
# ==========================================
def setup_rag():
    print(f"{CYAN}Loading Data...{RESET}")
    if not os.path.exists("./data"): 
        print(f"{RED}Error: 'data' folder missing.{RESET}")
        return None
    
    loader = DirectoryLoader(
        './data', 
        glob="**/*.md", 
        loader_cls=TextLoader,
        loader_kwargs={'encoding': 'utf-8'}
    )
    
    try:
        docs = loader.load()
    except Exception as e:
        print(f"{RED}Error reading files: {e}{RESET}")
        return None

    if not docs:
        print(f"{RED}Error: No files found in 'data/'{RESET}")
        return None
    
    splits = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200).split_documents(docs)
    
    print(f"{CYAN}Embedding with Ollama (nomic-embed-text)...{RESET}")
    vectorstore = Chroma.from_documents(
        documents=splits,
        embedding=OllamaEmbeddings(model="nomic-embed-text"),
        collection_name="cli_multitool_db"
    )
    return vectorstore.as_retriever(search_kwargs={"k": 3})

# ==========================================
# 🧠 PART 3: MAIN LOOP (The Router)
# ==========================================
def main():
    retriever = setup_rag()
    if not retriever: return

    llm = ChatOllama(model="llama3.2", temperature=0)

    print(f"\n{GREEN}=== SYSTEM READY (4 Tools Loaded) ==={RESET}")
    print("Try asking about: Time, Weather, Exchange Rates, or Product Policy.")
    print("Type 'exit' to quit.\n")

    while True:
        try:
            user_input = input(f"{YELLOW}You: {RESET}")
            if user_input.lower() in ["exit", "quit", "bye"]: break
            if not user_input.strip(): continue
            
            print(f"{CYAN}Thinking...{RESET}")

            # --- THE ROUTER ---
            # We teach the AI to select the right category
            router_prompt = f"""
            Classify the User Query into one of these categories:
            
            1. GET_TIME: Questions about time, date, "now", or time in a city.
            2. GET_WEATHER: Questions about weather, temperature, rain, or forecast.
            3. GET_RATE: Questions about currency, exchange rates, dollars, rupees.
            4. SEARCH_DOCS: Questions about the PRODUCT (installation, refund, warranty, errors).
            5. CHAT: General conversation (hello, thanks).

            EXAMPLES:
            "Time in London?" -> GET_TIME
            "Weather in Mumbai?" -> GET_WEATHER
            "Convert USD to INR" -> GET_RATE
            "Exchange rate for Euro" -> GET_RATE
            "How do I install?" -> SEARCH_DOCS
            "Hi there" -> CHAT

            User Query: "{user_input}"

            Output ONLY one word category.
            """
            
            decision = llm.invoke(router_prompt).content.strip().upper()
            
            final_answer = ""
            tool_msg = ""

            # --- ROUTING LOGIC ---
            if "GET_TIME" in decision:
                tool_msg = "[Tool Used: Checking Time]"
                data = get_current_time_func(user_input)
                final_answer = llm.invoke(f"The time is: {data}. Answer user: {user_input}").content

            elif "GET_WEATHER" in decision:
                tool_msg = "[Tool Used: Checking Weather]"
                data = get_weather_func(user_input)
                final_answer = llm.invoke(f"Weather data: {data}. Answer user: {user_input}").content
                
            elif "GET_RATE" in decision:
                tool_msg = "[Tool Used: Exchange Rate]"
                data = get_exchange_rate_func(user_input)
                final_answer = llm.invoke(f"Rate data: {data}. Answer user: {user_input}").content

            elif "SEARCH_DOCS" in decision:
                tool_msg = "[Tool Used: Reading Manual]"
                docs = retriever.invoke(user_input)
                context = "\n\n".join([d.page_content for d in docs])
                prompt = f"Answer based on context:\n{context}\n\nQuestion: {user_input}"
                final_answer = llm.invoke(prompt).content

            else:
                # Chat
                final_answer = llm.invoke(user_input).content

            # --- DISPLAY ---
            print(f"{GREEN}AI:{RESET} {final_answer}")
            if tool_msg:
                print(f"{CYAN}{tool_msg}{RESET}")
            print("-" * 40)

        except Exception as e:
            print(f"{RED}Error: {e}{RESET}")

if __name__ == "__main__":
    main()