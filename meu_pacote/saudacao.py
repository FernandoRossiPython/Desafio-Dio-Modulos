def dizer_ola(nome: str) -> str:
    """
    Retorna uma saudação personalizada.
    """
    if not nome:
        return "Olá!"
    return f"Olá, {nome}!"