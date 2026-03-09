class EntityNotFoundError(Exception):
    def __init__(self, entity_name: str, entity_id: int | None = None):
        self.entity_name = entity_name
        self.entity_id = entity_id
        if entity_id is not None:
            message = f"{entity_name} com id {entity_id} não foi encontrado."
        else:
            message = f"{entity_name} não foi encontrado."
        super().__init__(message)


class BusinessRuleError(Exception):
    """Erros de regras de negócio (validações de domínio)."""

    def __init__(self, message: str):
        super().__init__(message)

