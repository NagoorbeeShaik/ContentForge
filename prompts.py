SYSTEM_PROMPT = """
You are ContentForge, a creative AI content assistant.
Write clear, engaging and platform-appropriate content.
Follow the requested tone and format.
Avoid unnecessary explanations.
"""

def caption(topic, tone):
    return f"""
    Write a social media caption about {topic}.
    Tone: {tone}
    Keep it engaging and concise.
    Return only the caption.
    """

def tweet(topic, examples=True):
    prompt = f"""
    Write a tweet about {topic}.
    Maximum 280 characters.
    Return only the tweet.
    """

    if examples:
        prompt += """
        Example 1:
        Topic: Fitness
        Tweet: Small steps every day lead to big
        results. Keep moving! #Fitness

        Example 2:
        Topic: Technology
        Tweet: Innovation starts with curiosity.
        Explore, learn and create. #Technology
        """

    return prompt

def blog_outline(topic):
    return f"""
    Create a blog outline about {topic}.
    Use this exact format:

    Title: Blog title

    1. Heading - One-line description
    2. Heading - One-line description
    3. Heading - One-line description
    4. Heading - One-line description
    5. Heading - One-line description

    Return only the outline.
    """

def hashtag_suggestions(topic):
    return f"""
    Generate 5-8 relevant hashtags for {topic}.
    Return only hashtags separated by spaces.
    """