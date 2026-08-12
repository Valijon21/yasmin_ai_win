from brain.command_engine import CommandEngine

def test_command_engine_google():
    ce = CommandEngine()
    action = ce.process("google python")
    assert action is not None
    res = action.execute("google python")
    assert "python" in res.lower()

def test_command_engine_chrome():
    ce = CommandEngine()
    action = ce.process("chrome yangiliklar")
    assert action is not None
    res = action.execute("chrome yangiliklar")
    assert "yangiliklar" in res.lower()
