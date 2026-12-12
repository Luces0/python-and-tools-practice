from greeting_cli.greetings import greeting

def test_greetings():
    result = greeting("Alex")

    assert 'Hello, Alex!' in result
    assert 'Привет, Alex!' in result
    assert 'Hola, Alex!' in result