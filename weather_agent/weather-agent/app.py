import os
except Exception:
# ignore parsing errors and continue
if stream:
print(chunk)
# After streaming finishes, final_text should contain the last content
except Exception as e:
# If streaming is not supported or an error occurs, fall back to invoke-like behavior
try:
outputs = graph.invoke(inputs)
# `invoke` typically returns a dict of outputs — attempt to extract
if isinstance(outputs, dict):
# Try common keys
for k in ("output", "text", "message", "messages"):
if k in outputs:
final_text = str(outputs[k])
break
else:
final_text = str(outputs)
else:
final_text = str(outputs)
except Exception as e2:
final_text = f"Agent error: {e} (fallback error: {e2})"


# If the model asked to call a tool, the prebuilt agent will have used our `get_weather` function
# and the final_text should include a coherent user-facing answer. Return it.
return final_text




# ---------- Simple CLI interface ----------


def run_cli():
print("\nWeather Agent (LangGraph) — CLI\nType 'quit' or 'exit' to stop.\n")
while True:
q = input("You: ").strip()
if not q:
continue
if q.lower() in ("quit", "exit"):
print("Goodbye!")
break
# Ask agent and print result
print("Agent: (thinking...)")
try:
answer = ask_agent(q, stream=True)
print("\n\nFinal answer:\n", answer)
except KeyboardInterrupt:
print("\nInterrupted.")
except Exception as e:
print("Error while asking agent:", e)




# ---------- FastAPI server (optional) ----------


app = FastAPI(title="Weather Agent (LangGraph)")


class Query(BaseModel):
question: str


@app.post("/chat")
def chat(q: Query):
try:
ans = ask_agent(q.question)
return {"answer": ans}
except Exception as e:
raise HTTPException(status_code=500, detail=str(e))




# If run directly, start CLI. Users can run uvicorn to serve the HTTP API.
if __name__ == "__main__":
run_cli()