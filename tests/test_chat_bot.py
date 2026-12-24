from chat_bot import SimpleBot


def test_greeting_response():
    bot = SimpleBot()
    reply = bot.get_response("hello")
    assert any(word in reply.lower() for word in ("hello", "hi", "hey"))


def test_math_expression():
    bot = SimpleBot()
    assert bot.get_response("2 + 3 * 4") == "Answer: 14"


def test_help_response():
    bot = SimpleBot()
    reply = bot.get_response("help")
    assert "time" in reply.lower() or "try:" in reply.lower()


def test_fallback_response():
    bot = SimpleBot()
    reply = bot.get_response("xyzzy_unknown_query")
    assert "help" in reply.lower() or "understand" in reply.lower() or "know" in reply.lower()
