from langchain_ollama import ChatOllama
import shutil
import traceback


def call_ollama_invoke(text: str, model: str = "qwen3.5:0.8b") -> str:
    """Instantiate `ChatOllama` for `model` and invoke the model with `text`.
    Returns the text content of the response (or the str() of the response as fallback).
    """
    client = ChatOllama(model=model)
    resp = client.invoke(text)
    return getattr(resp, "content", str(resp))


def _test_chatollama():
    """Small self-test: check for `ollama` CLI, instantiate ChatOllama,
    and attempt a safe call. Prints diagnostics instead of raising.
    """

    print("\n=== ChatOllama self-test ===")

    # Check for ollama CLI presence first (ChatOllama requires it)
    if not shutil.which("ollama"):
        print("ollama CLI not found in PATH. Install ollama to run local models:")
        print("  https://ollama.com/docs/installation")
        return
    else:
        print("Found ollama CLI at:", shutil.which("ollama"))

    model = "qwen3.5:0.8b"
    try:
        content = call_ollama_invoke("Hello from self-test: please reply with one short sentence.", model=model)
        print("invoke response (trim):", str(content)[:800])
    except Exception as e:
        print("Error while calling ChatOllama:", e)
        traceback.print_exc()


if __name__ == "__main__":
    _test_chatollama()
