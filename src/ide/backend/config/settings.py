from pydantic_settings import BaseSettings
from pydantic import field_validator
import secrets


class Settings(BaseSettings):
    """Configurações da aplicação - Todos os dados sensíveis devem estar no arquivo .env"""

    # Banco de Dados (OBRIGATÓRIO - deve ser definido no .env)
    DATABASE_URL: str

    # API
    PROJECT_NAME: str = "RehabSense API"
    VERSION: str = "1.0.0"
    DEBUG: bool = False

    # Segurança (OBRIGATÓRIO - deve ser definido no .env)
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 720  # 12 horas

    # OpenAI (OBRIGATÓRIO - deve ser definido no .env)
    OPENAI_API_KEY: str

    @field_validator("SECRET_KEY")
    @classmethod
    def validate_secret_key(cls, v: str) -> str:
        """Valida se SECRET_KEY está configurada adequadamente e é segura"""
        if not v:
            raise ValueError("SECRET_KEY deve ser definida no arquivo .env")

        # Verificar valores inseguros padrão
        insecure_values = [
            "your-secret-key",
            "change-me",
            "secret",
            "password",
            "123456",
        ]

        if any(insecure in v.lower() for insecure in insecure_values):
            raise ValueError(
                "SECRET_KEY parece ser insegura. "
                "Gere uma chave segura com: python -c 'import secrets; print(secrets.token_urlsafe(32))'"
            )

        if len(v) < 32:
            raise ValueError(
                "SECRET_KEY deve ter pelo menos 32 caracteres. "
                "Gere uma chave segura com: python -c 'import secrets; print(secrets.token_urlsafe(32))'"
            )

        return v

    @field_validator("DATABASE_URL")
    @classmethod
    def validate_database_url(cls, v: str) -> str:
        """Valida se DATABASE_URL está configurada adequadamente"""
        if not v:
            raise ValueError("DATABASE_URL deve ser definida no arquivo .env")
        return v

    @field_validator("OPENAI_API_KEY")
    @classmethod
    def validate_openai_api_key(cls, v: str) -> str:
        """Valida se OPENAI_API_KEY está configurada"""
        if not v:
            raise ValueError("OPENAI_API_KEY deve ser definida no arquivo .env")
        if not v.startswith("sk-"):
            raise ValueError("OPENAI_API_KEY parece ser inválida (deve começar com 'sk-')")
        return v

    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "ignore"


settings = Settings()
