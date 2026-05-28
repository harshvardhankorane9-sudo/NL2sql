"""
Configuration Management for MF Chatbot
========================================

Loads configuration from environment variables and provides
centralized access to all settings.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Project root directory
PROJECT_ROOT = Path(__file__).parent


class Config:
    """Application configuration"""
    
    # Database Configuration
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://mf_research:awgdt37fjxn4oe8@34.93.126.207:5432/tvaweb"
    )
    
    # Gemini API Configuration
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GEMINI_REASONING_MODEL: str = os.getenv("GEMINI_REASONING_MODEL", "gemini-2.5-flash")
    GEMINI_OUTPUT_MODEL: str = os.getenv("GEMINI_OUTPUT_MODEL", "gemini-2.0-flash")
    GEMINI_EMBEDDING_MODEL: str = "gemini-embedding-exp-03-07"

    # Optional: OpenAI for embeddings (better semantic search)
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-small"
    
    # Memory Settings
    MAX_CONTEXT_MESSAGES: int = int(os.getenv("MAX_CONTEXT_MESSAGES", "5"))
    SESSION_TIMEOUT_HOURS: int = int(os.getenv("SESSION_TIMEOUT_HOURS", "24"))
    
    # UI Settings
    SIDEBAR_COLLAPSED: bool = os.getenv("SIDEBAR_COLLAPSED", "false").lower() == "true"
    MAX_SIDEBAR_SESSIONS: int = int(os.getenv("MAX_SIDEBAR_SESSIONS", "10"))
    
    # Knowledge Base Settings
    KNOWLEDGE_DIR: Path = PROJECT_ROOT / "knowledge"
    MAX_KNOWLEDGE_RESULTS: int = 5
    
    # Agent Settings
    AGENT_NAME: str = "MF Research Assistant"
    AGENT_DESCRIPTION: str = "AI-powered mutual fund research assistant with SEBI-compliant responses"
    
    # SEBI Compliance
    MANDATORY_DISCLAIMER: str = (
        "⚠️ **Disclaimer:** Mutual fund investments are subject to market risks. "
        "Please read all scheme related documents carefully. Past performance may or "
        "may not be sustained in the future. The analysis provided is based on historical "
        "data and should not be construed as investment advice."
    )
    
    # Prohibited phrases (SEBI compliance)
    PROHIBITED_PHRASES: list = [
        "will outperform",
        "expected to generate",
        "likely to deliver",
        "guaranteed returns",
        "will give",
        "should generate",
    ]
    
    def validate(self) -> bool:
        """Validate required configuration"""
        errors = []
        
        if not self.GEMINI_API_KEY:
            errors.append("GEMINI_API_KEY is required")
        
        if not self.DATABASE_URL:
            errors.append("DATABASE_URL is required")
        
        if not self.KNOWLEDGE_DIR.exists():
            errors.append(f"Knowledge directory not found: {self.KNOWLEDGE_DIR}")
        
        if errors:
            print("❌ Configuration errors:")
            for error in errors:
                print(f"  - {error}")
            return False
        
        return True
    
    def display(self):
        """Display configuration (safe - no secrets)"""
        print("=" * 60)
        print("MF CHATBOT CONFIGURATION")
        print("=" * 60)
        print(f"Agent Name: {self.AGENT_NAME}")
        print(f"Database: {self.DATABASE_URL.split('@')[1]}")  # Hide credentials
        print(f"Gemini Model (Reasoning): {self.GEMINI_REASONING_MODEL}")
        print(f"Gemini Model (Output): {self.GEMINI_OUTPUT_MODEL}")
        print(f"Gemini API Key: {'✅ Set' if self.GEMINI_API_KEY else '❌ Missing'}")
        print(f"OpenAI API Key: {'✅ Set' if self.OPENAI_API_KEY else '⚠️  Optional (for better embeddings)'}")
        print(f"Knowledge Dir: {self.KNOWLEDGE_DIR}")
        print(f"Max Context Messages: {self.MAX_CONTEXT_MESSAGES}")
        print(f"Session Timeout: {self.SESSION_TIMEOUT_HOURS} hours")
        print(f"Max Sidebar Sessions: {self.MAX_SIDEBAR_SESSIONS}")
        print("=" * 60)


# Global configuration instance
config = Config()


# Validation function
def check_config() -> bool:
    """Check if configuration is valid"""
    return config.validate()


if __name__ == "__main__":
    # Display configuration when run directly
    config.display()
    
    # Validate
    if config.validate():
        print("\n✅ Configuration is valid!")
    else:
        print("\n❌ Configuration has errors. Please fix them.")