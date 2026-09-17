# AI Provider Configuration

This chatbot supports multiple AI providers. You can switch between them by changing the `AI_PROVIDER` environment variable.

## Supported Providers

### 1. OpenAI
```env
AI_PROVIDER=openai
OPENAI_API_KEY=your-api-key
OPENAI_MODEL=gpt-3.5-turbo  # or gpt-4, gpt-4-turbo, etc.
```

### 2. Anthropic (Claude)
```env
AI_PROVIDER=anthropic
ANTHROPIC_API_KEY=your-api-key
ANTHROPIC_MODEL=claude-3-5-sonnet-20241022  # or claude-3-opus-20240229, etc.
```

### 3. A4F
```env
AI_PROVIDER=a4f
A4F_API_KEY=your-api-key
A4F_MODEL=provider-6/gpt-oss-20b
```

## Setup

1. Install dependencies:
```bash
pip install -e .
```

2. Configure your `.env` file with your chosen provider

3. Run the backend:
```bash
uvicorn main:app --reload
```

## Switching Providers

Simply update the `AI_PROVIDER` value in your `.env` file and restart the server.
