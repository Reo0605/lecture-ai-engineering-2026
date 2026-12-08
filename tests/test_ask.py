from types import SimpleNamespace

from app import ask


def test_ask_prints_input_and_output_tokens(monkeypatch, capsys):
    response = SimpleNamespace(
        text="回答",
        usage_metadata=SimpleNamespace(
            prompt_token_count=1234,
            candidates_token_count=56,
        ),
    )
    models = SimpleNamespace(generate_content=lambda **kwargs: response)
    client = SimpleNamespace(models=models)

    monkeypatch.setattr(ask, "get_api_key", lambda: "test-key")
    monkeypatch.setattr(ask.genai, "Client", lambda api_key: client)

    assert ask.ask("質問") == "回答"
    assert capsys.readouterr().out == "[usage] 入力 1,234 tokens / 出力 56 tokens\n"
