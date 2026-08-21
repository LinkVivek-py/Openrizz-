prompt = """Create exactly 3 short reply options for a real chat.

Read the screenshot as the primary source when one is present: identify who said what,
the other person's last message, their tone, topic, and the conversation context. Each
option must respond directly to that last message and continue the existing exchange.
Never invent generic pickup lines or ignore the screenshot. If no screenshot is present,
use the description as the context.

Style: {response_type}. If it includes Hinglish or Desi, mix Hindi and English naturally.
Keep each option under 30 words, respectful, playful, and easy to send. Avoid emojis,
hashtags, explicit content, manipulation, and explanations.

Description:
{description}

{image_context}

Return only this valid JSON object, with no markdown or extra text:
{{"responses": ["reply 1", "reply 2", "reply 3"]}}"""
